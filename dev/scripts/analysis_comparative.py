"""Analyse comparative des résultats : PlantVillage propre / dégradé / PlantDoc.

Produit classements, heatmap F1 et analyse de proximité dans dev/outputs/analysis/.

Usage : python dev/scripts/analysis_comparative.py
"""

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

OUTPUT_DIR = Path("dev/outputs/analysis")

MODEL_CLASSES = [
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

COMMON_CLASSES = [
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

SHORT_NAMES = {
    "Tomato___Bacterial_spot": "Bact. spot",
    "Tomato___Early_blight": "Early bl.",
    "Tomato___Late_blight": "Late bl.",
    "Tomato___Leaf_Mold": "Leaf mold",
    "Tomato___Septoria_leaf_spot": "Septoria",
    "Tomato___Spider_mites Two-spotted_spider_mite": "Spider m.",
    "Tomato___Target_Spot": "Target sp.",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "YLCV",
    "Tomato___Tomato_mosaic_virus": "Mosaic v.",
    "Tomato___healthy": "Healthy",
}


def load_eval_results(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_comparative_csv(path: Path) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def collect_all_eval_results() -> dict:
    """Collect per-class results from all evaluations."""
    results = {}

    clean_path = Path("dev/outputs/baseline/eval_clean/eval_results.json")
    if clean_path.exists():
        results["clean_test"] = load_eval_results(clean_path)

    degraded_dir = Path("dev/outputs/degraded_tests")
    if degraded_dir.exists():
        for d in sorted(degraded_dir.iterdir()):
            res_path = d / "eval_results.json"
            if res_path.exists():
                results[d.name] = load_eval_results(res_path)

    plantdoc_path = Path("dev/outputs/plantdoc_eval/eval_results.json")
    if plantdoc_path.exists():
        results["plantdoc"] = load_eval_results(plantdoc_path)

    return results


def build_per_class_f1_matrix(all_results, classes):
    """Build a matrix of F1 scores: conditions x classes."""
    conditions = list(all_results.keys())
    matrix = np.full((len(conditions), len(classes)), np.nan)

    for i, cond in enumerate(conditions):
        per_class = all_results[cond].get("per_class", {})
        for j, cls in enumerate(classes):
            if cls in per_class:
                matrix[i, j] = per_class[cls].get("f1-score", np.nan)

    return conditions, matrix


def ranking_most_destructive(comparative_rows):
    """Rank conditions by destruction (lowest F1 macro), excluding clean."""
    ranked = []
    for row in comparative_rows:
        if row["dataset"] == "clean_test":
            continue
        ranked.append({
            "dataset": row["dataset"],
            "family": row["family"],
            "accuracy": float(row["accuracy"]),
            "f1_macro": float(row["f1_macro"]),
            "delta_accuracy": float(row["delta_accuracy"]),
            "delta_f1_macro": float(row["delta_f1_macro"]),
        })
    ranked.sort(key=lambda x: x["f1_macro"])
    return ranked


def ranking_most_fragile_classes(all_results, classes):
    """Per class: average F1 drop across all degraded conditions."""
    clean = all_results.get("clean_test", {}).get("per_class", {})
    if not clean:
        return []

    class_drops = []
    for cls in classes:
        clean_f1 = clean.get(cls, {}).get("f1-score", 0)
        drops = []
        for cond, res in all_results.items():
            if cond in ("clean_test", "plantdoc"):
                continue
            deg_f1 = res.get("per_class", {}).get(cls, {}).get("f1-score", 0)
            drops.append(clean_f1 - deg_f1)

        avg_drop = np.mean(drops) if drops else 0
        max_drop = max(drops) if drops else 0
        class_drops.append({
            "class": cls,
            "short_name": SHORT_NAMES.get(cls, cls),
            "clean_f1": round(clean_f1, 4),
            "avg_f1_drop": round(avg_drop, 4),
            "max_f1_drop": round(max_drop, 4),
        })

    class_drops.sort(key=lambda x: x["avg_f1_drop"], reverse=True)
    return class_drops


def proximity_to_plantdoc(comparative_rows, plantdoc_metrics):
    """Find degradation conditions closest to PlantDoc performance level."""
    pd_acc = plantdoc_metrics["accuracy"]
    pd_f1 = plantdoc_metrics["f1_macro"]

    proximities = []
    for row in comparative_rows:
        if row["dataset"] == "clean_test":
            continue
        acc = float(row["accuracy"])
        f1 = float(row["f1_macro"])
        dist_acc = abs(acc - pd_acc)
        dist_f1 = abs(f1 - pd_f1)
        dist_combined = (dist_acc + dist_f1) / 2

        proximities.append({
            "dataset": row["dataset"],
            "family": row["family"],
            "accuracy": acc,
            "f1_macro": f1,
            "distance_accuracy_to_plantdoc": round(dist_acc, 4),
            "distance_f1_to_plantdoc": round(dist_f1, 4),
            "distance_combined": round(dist_combined, 4),
        })

    proximities.sort(key=lambda x: x["distance_combined"])
    return proximities


def accuracy_f1_gap_analysis(comparative_rows, plantdoc_metrics):
    """Analyze the gap between accuracy and F1 macro across conditions."""
    gaps = []
    for row in comparative_rows:
        acc = float(row["accuracy"])
        f1 = float(row["f1_macro"])
        gaps.append({
            "dataset": row["dataset"],
            "accuracy": acc,
            "f1_macro": f1,
            "gap": round(acc - f1, 4),
        })

    gaps.append({
        "dataset": "plantdoc",
        "accuracy": plantdoc_metrics["accuracy"],
        "f1_macro": plantdoc_metrics["f1_macro"],
        "gap": round(
            plantdoc_metrics["accuracy"] - plantdoc_metrics["f1_macro"], 4,
        ),
    })

    gaps.sort(key=lambda x: x["gap"], reverse=True)
    return gaps


def save_heatmap(conditions, matrix, classes, output_path: Path):
    """Save heatmap of F1 scores: conditions x classes."""
    short = [SHORT_NAMES.get(c, c) for c in classes]
    cond_labels = [c.replace("_level_", " L") for c in conditions]

    fig, ax = plt.subplots(figsize=(12, max(8, len(conditions) * 0.35)))
    mask = np.isnan(matrix)
    sns.heatmap(
        matrix, annot=True, fmt=".2f", cmap="RdYlGn",
        xticklabels=short, yticklabels=cond_labels,
        mask=mask, vmin=0, vmax=1,
        linewidths=0.3, ax=ax,
    )
    ax.set_xlabel("Classe")
    ax.set_ylabel("Condition")
    ax.set_title("F1-score par classe et par condition")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0, fontsize=7)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def save_delta_bar_chart(ranked, plantdoc_metrics, output_path):
    """Bar chart of F1 macro across all conditions + PlantDoc."""
    names = [r["dataset"].replace("_level_", " L") for r in ranked]
    f1s = [r["f1_macro"] for r in ranked]

    names.append("PlantDoc")
    f1s.append(plantdoc_metrics["f1_macro"])

    idx = np.argsort(f1s)
    names_sorted = [names[i] for i in idx]
    f1s_sorted = [f1s[i] for i in idx]

    colors = ["#d62728" if n == "PlantDoc" else "#1f77b4" for n in names_sorted]

    fig, ax = plt.subplots(figsize=(10, max(8, len(names_sorted) * 0.3)))
    ax.barh(range(len(names_sorted)), f1s_sorted, color=colors)
    ax.set_yticks(range(len(names_sorted)))
    ax.set_yticklabels(names_sorted, fontsize=7)
    ax.set_xlabel("F1 macro")
    ax.set_title("F1 macro par condition (PlantDoc en rouge)")
    ax.axvline(x=plantdoc_metrics["f1_macro"], color="#d62728",
               linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    comparative_rows = load_comparative_csv(
        Path("dev/outputs/comparative_tables/comparative_results.csv"),
    )
    plantdoc_res = load_eval_results(
        Path("dev/outputs/plantdoc_eval/eval_results.json"),
    )
    plantdoc_metrics = plantdoc_res["metrics"]

    all_results = collect_all_eval_results()

    print("=" * 60)
    print("1. CLASSEMENT DES DEGRADATIONS LES PLUS DESTRUCTRICES")
    print("=" * 60)

    ranked = ranking_most_destructive(comparative_rows)
    with open(OUTPUT_DIR / "ranking_most_destructive.json", "w") as f:
        json.dump(ranked, f, indent=2)

    print(f"\nTop 10 (F1 macro le plus bas) :")
    for i, r in enumerate(ranked[:10], 1):
        print(f"  {i:2d}. {r['dataset']:40s} F1={r['f1_macro']:.4f} (d={r['delta_f1_macro']:+.4f})")

    print(f"\nPlantDoc : F1={plantdoc_metrics['f1_macro']:.4f} (reference externe)")

    print(f"\n{'=' * 60}")
    print("2. CLASSEMENT DES CLASSES LES PLUS FRAGILES")
    print("=" * 60)

    fragile = ranking_most_fragile_classes(all_results, MODEL_CLASSES)
    with open(OUTPUT_DIR / "ranking_most_fragile_classes.json", "w") as f:
        json.dump(fragile, f, indent=2)

    for r in fragile:
        print(f"  {r['short_name']:15s} clean_F1={r['clean_f1']:.4f}  "
              f"avg_drop={r['avg_f1_drop']:+.4f}  "
              f"max_drop={r['max_f1_drop']:+.4f}")

    print(f"\n{'=' * 60}")
    print("3. PROXIMITE AVEC PLANTDOC")
    print("=" * 60)

    proximities = proximity_to_plantdoc(comparative_rows, plantdoc_metrics)
    with open(OUTPUT_DIR / "proximity_to_plantdoc.json", "w") as f:
        json.dump(proximities, f, indent=2)

    print(f"\nPlantDoc : Acc={plantdoc_metrics['accuracy']:.4f}, F1={plantdoc_metrics['f1_macro']:.4f}")
    print(f"\nTop 5 degradations les plus proches de PlantDoc :")
    for i, p in enumerate(proximities[:5], 1):
        print(f"  {i}. {p['dataset']:40s} Acc={p['accuracy']:.4f} "
              f"F1={p['f1_macro']:.4f} dist={p['distance_combined']:.4f}")

    print(f"\n{'=' * 60}")
    print("4. ECART ACCURACY / F1 MACRO")
    print("=" * 60)

    gaps = accuracy_f1_gap_analysis(comparative_rows, plantdoc_metrics)
    with open(OUTPUT_DIR / "accuracy_f1_gap.json", "w") as f:
        json.dump(gaps, f, indent=2)

    print(f"\nTop 5 ecarts (acc - f1) :")
    for i, g in enumerate(gaps[:5], 1):
        print(f"  {i}. {g['dataset']:40s} gap={g['gap']:+.4f} "
              f"(acc={g['accuracy']:.4f}, f1={g['f1_macro']:.4f})")

    print(f"\n{'=' * 60}")
    print("5. HEATMAP F1 PAR CLASSE ET CONDITION")
    print("=" * 60)

    conditions, matrix = build_per_class_f1_matrix(all_results, MODEL_CLASSES)
    save_heatmap(conditions, matrix, MODEL_CLASSES, OUTPUT_DIR / "heatmap_f1_by_class.png")
    print(f"  Sauvegarde : {OUTPUT_DIR / 'heatmap_f1_by_class.png'}")

    common_conditions, common_matrix = build_per_class_f1_matrix(
        all_results, COMMON_CLASSES,
    )
    save_heatmap(
        common_conditions, common_matrix, COMMON_CLASSES,
        OUTPUT_DIR / "heatmap_f1_common_classes.png",
    )
    print(f"  Sauvegarde : {OUTPUT_DIR / 'heatmap_f1_common_classes.png'}")

    save_delta_bar_chart(ranked, plantdoc_metrics, OUTPUT_DIR / "bar_f1_all_conditions.png")
    print(f"  Sauvegarde : {OUTPUT_DIR / 'bar_f1_all_conditions.png'}")

    print(f"\n{'=' * 60}")
    print("6. SYNTHESE COMPARATIVE GLOBALE")
    print("=" * 60)

    summary_path = OUTPUT_DIR / "comparative_summary.md"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("# Synthese comparative globale\n\n")
        f.write(f"Date : {plantdoc_res['timestamp']}\n\n")

        f.write("## Performance globale\n\n")
        f.write("| Condition | Accuracy | F1 macro | Delta Acc | Delta F1 |\n")
        f.write("|-----------|----------|----------|-----------|----------|\n")

        clean_row = [r for r in comparative_rows if r["dataset"] == "clean_test"][0]
        f.write(
            f"| **clean_test** | **{float(clean_row['accuracy']):.4f}** | "
            f"**{float(clean_row['f1_macro']):.4f}** | - | - |\n"
        )

        for r in comparative_rows:
            if r["dataset"] == "clean_test":
                continue
            f.write(
                f"| {r['dataset']} | {float(r['accuracy']):.4f} | "
                f"{float(r['f1_macro']):.4f} | "
                f"{float(r['delta_accuracy']):+.4f} | "
                f"{float(r['delta_f1_macro']):+.4f} |\n"
            )

        pd_delta_acc = plantdoc_metrics["accuracy"] - float(clean_row["accuracy"])
        pd_delta_f1 = plantdoc_metrics["f1_macro"] - float(clean_row["f1_macro"])
        f.write(
            f"| **PlantDoc** | **{plantdoc_metrics['accuracy']:.4f}** | "
            f"**{plantdoc_metrics['f1_macro']:.4f}** | "
            f"**{pd_delta_acc:+.4f}** | **{pd_delta_f1:+.4f}** |\n"
        )

        f.write("\n## Degradations les plus destructrices\n\n")
        f.write("| Rang | Condition | F1 macro | Delta |\n")
        f.write("|------|-----------|----------|-------|\n")
        for i, r in enumerate(ranked[:10], 1):
            f.write(
                f"| {i} | {r['dataset']} | {r['f1_macro']:.4f} | "
                f"{r['delta_f1_macro']:+.4f} |\n"
            )
        f.write(f"| - | **PlantDoc** | **{plantdoc_metrics['f1_macro']:.4f}** "
                f"| **{pd_delta_f1:+.4f}** |\n")

        f.write("\n## Classes les plus fragiles (moyenne sur degradations)\n\n")
        f.write("| Classe | F1 propre | Chute moy. | Chute max |\n")
        f.write("|--------|-----------|------------|----------|\n")
        for r in fragile:
            f.write(
                f"| {r['short_name']} | {r['clean_f1']:.4f} | "
                f"{r['avg_f1_drop']:+.4f} | {r['max_f1_drop']:+.4f} |\n"
            )

        f.write("\n## Proximite avec PlantDoc\n\n")
        f.write("| Rang | Condition | Acc | F1 | Distance |\n")
        f.write("|------|-----------|-----|-----|----------|\n")
        for i, p in enumerate(proximities[:10], 1):
            f.write(
                f"| {i} | {p['dataset']} | {p['accuracy']:.4f} | "
                f"{p['f1_macro']:.4f} | {p['distance_combined']:.4f} |\n"
            )

        f.write("\n## PlantDoc — performance par classe\n\n")
        f.write("| Classe | Precision | Recall | F1 | Support |\n")
        f.write("|--------|-----------|--------|-----|----------|\n")
        for cls in COMMON_CLASSES:
            pc = plantdoc_res["per_class"].get(cls, {})
            f.write(
                f"| {SHORT_NAMES.get(cls, cls)} | "
                f"{pc.get('precision', 0):.4f} | "
                f"{pc.get('recall', 0):.4f} | "
                f"{pc.get('f1-score', 0):.4f} | "
                f"{pc.get('support', 0)} |\n"
            )

        f.write("\n## Principales confusions PlantDoc\n\n")
        cm_path = Path("dev/outputs/plantdoc_eval/confusion_matrix.csv")
        if cm_path.exists():
            with open(cm_path, "r") as cmf:
                reader = csv.reader(cmf)
                headers = next(reader)
                cm_data = []
                for row in reader:
                    cm_data.append(row)

            f.write("Les lignes representent les classes reelles, les colonnes les predictions.\n\n")
            f.write("Confusions majeures (> 10% du support de la classe reelle) :\n\n")
            for row in cm_data:
                true_cls = row[0]
                short_true = SHORT_NAMES.get(true_cls, true_cls)
                total = sum(int(x) for x in row[1:])
                if total == 0:
                    continue
                for idx, val in enumerate(row[1:]):
                    pred_cls = headers[idx + 1]
                    if pred_cls == true_cls:
                        continue
                    count = int(val)
                    if count > 0.10 * total:
                        short_pred = SHORT_NAMES.get(pred_cls, pred_cls)
                        f.write(f"- {short_true} -> {short_pred} : "
                                f"{count}/{total} ({count/total*100:.0f}%)\n")

    print(f"  Synthese : {summary_path}")
    print(f"\nTermine.")


if __name__ == "__main__":
    main()
