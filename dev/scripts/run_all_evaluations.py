"""Évalue la baseline sur le test propre et tous les jeux dégradés.

Usage : python dev/scripts/run_all_evaluations.py --config dev/config/baseline.yaml
"""

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from evaluate import evaluate_and_save


def main():
    parser = argparse.ArgumentParser(
        description="Évaluation batch sur test propre + tous les jeux dégradés.",
    )
    parser.add_argument(
        "--config", type=str, default="dev/config/baseline.yaml",
    )
    parser.add_argument(
        "--generation-report", type=str,
        default="dev/data/plantvillage/altered/test/generation_report.json",
    )
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    with open(args.generation_report, "r", encoding="utf-8") as f:
        gen_report = json.load(f)

    model_path = str(
        Path(config["output"]["dir"]) / "best_model.pth",
    )
    num_classes = config["data"]["num_classes"]
    image_size = config["data"]["image_size"]
    splits_dir = Path(config["data"]["splits_dir"])
    altered_dir = Path(gen_report["output_dir"])

    base_output = Path("dev/outputs")
    baseline_eval_dir = base_output / "baseline" / "eval_clean"
    degraded_output_dir = base_output / "degraded_tests"
    comparative_dir = base_output / "comparative_tables"

    # --- 1. Évaluer sur le test propre ---
    print("=" * 60)
    print("ÉVALUATION SUR LE TEST PROPRE")
    print("=" * 60)

    clean_metrics = evaluate_and_save(
        model_path=model_path,
        test_dir=str(splits_dir / "test"),
        output_dir=str(baseline_eval_dir),
        num_classes=num_classes,
        image_size=image_size,
        dataset_label="clean_test",
    )

    print(f"  Accuracy : {clean_metrics['accuracy']:.4f}")
    print(f"  F1 macro : {clean_metrics['f1_macro']:.4f}")

    # --- 2. Évaluer sur chaque jeu dégradé ---
    print(f"\n{'=' * 60}")
    print(f"ÉVALUATION SUR LES {len(gen_report['variants'])} JEUX DÉGRADÉS")
    print("=" * 60)

    rows = []

    rows.append({
        "dataset": "clean_test",
        "family": "-",
        "degradation": "-",
        "level": "-",
        "param_value": "-",
        "accuracy": clean_metrics["accuracy"],
        "precision_macro": clean_metrics["precision_macro"],
        "recall_macro": clean_metrics["recall_macro"],
        "f1_macro": clean_metrics["f1_macro"],
        "delta_accuracy": 0.0,
        "delta_f1_macro": 0.0,
    })

    for i, variant in enumerate(gen_report["variants"], 1):
        vdir = variant["dir"]
        test_path = altered_dir / vdir
        out_path = degraded_output_dir / vdir

        label_parts = [variant["name"]]
        if "level" in variant and variant["level"] is not None:
            label_parts.append(f"L{variant['level']}")
        label = "_".join(label_parts)

        family = variant.get("family", "composite")
        name = variant["name"]
        level = variant.get("level", "-")
        param = variant.get("param_value", "-")
        if isinstance(param, dict):
            param = "; ".join(f"{k}={v}" for k, v in param.items())

        print(f"\n[{i}/{len(gen_report['variants'])}] {vdir}")

        metrics = evaluate_and_save(
            model_path=model_path,
            test_dir=str(test_path),
            output_dir=str(out_path),
            num_classes=num_classes,
            image_size=image_size,
            dataset_label=vdir,
        )

        delta_acc = metrics["accuracy"] - clean_metrics["accuracy"]
        delta_f1 = metrics["f1_macro"] - clean_metrics["f1_macro"]

        print(f"  Acc={metrics['accuracy']:.4f} (d={delta_acc:+.4f})  "
              f"F1={metrics['f1_macro']:.4f} (d={delta_f1:+.4f})")

        rows.append({
            "dataset": vdir,
            "family": family,
            "degradation": name,
            "level": str(level),
            "param_value": str(param),
            "accuracy": metrics["accuracy"],
            "precision_macro": metrics["precision_macro"],
            "recall_macro": metrics["recall_macro"],
            "f1_macro": metrics["f1_macro"],
            "delta_accuracy": round(delta_acc, 5),
            "delta_f1_macro": round(delta_f1, 5),
        })

    # --- 3. Tableau comparatif ---
    print(f"\n{'=' * 60}")
    print("TABLEAU COMPARATIF")
    print("=" * 60)

    comparative_dir.mkdir(parents=True, exist_ok=True)

    csv_path = comparative_dir / "comparative_results.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    md_path = comparative_dir / "comparative_results.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Tableau comparatif — Baseline vs jeux dégradés\n\n")
        f.write(f"- **Date** : {datetime.now().isoformat()}\n")
        f.write(f"- **Modèle** : {model_path}\n")
        f.write(f"- **Baseline accuracy** : {clean_metrics['accuracy']:.4f}\n")
        f.write(f"- **Baseline F1 macro** : {clean_metrics['f1_macro']:.4f}\n\n")

        headers = [
            "Dataset", "Famille", "Dégradation", "Niveau", "Paramètre",
            "Accuracy", "Prec. macro", "Rec. macro", "F1 macro",
            "Δ Accuracy", "Δ F1 macro",
        ]
        f.write("| " + " | ".join(headers) + " |\n")
        f.write("| " + " | ".join(["---"] * len(headers)) + " |\n")

        for row in rows:
            vals = [
                row["dataset"],
                row["family"],
                row["degradation"],
                str(row["level"]),
                str(row["param_value"]),
                f"{row['accuracy']:.4f}",
                f"{row['precision_macro']:.4f}",
                f"{row['recall_macro']:.4f}",
                f"{row['f1_macro']:.4f}",
                f"{row['delta_accuracy']:+.4f}",
                f"{row['delta_f1_macro']:+.4f}",
            ]
            f.write("| " + " | ".join(vals) + " |\n")

    full_results = {
        "timestamp": datetime.now().isoformat(),
        "model_path": model_path,
        "clean_test_metrics": clean_metrics,
        "n_degraded_variants": len(gen_report["variants"]),
        "results": rows,
    }
    with open(comparative_dir / "comparative_results.json", "w") as f:
        json.dump(full_results, f, indent=2)

    print(f"\nTableau CSV : {csv_path}")
    print(f"Tableau MD  : {md_path}")
    print(f"\nTerminé — {len(rows)} évaluations (1 propre + {len(rows) - 1} dégradées).")


if __name__ == "__main__":
    main()
