"""Agrège les résultats du benchmark inter-architectures en un tableau comparatif.

Lit les eval_results.json de chaque modèle et produit model_comparison.{json,csv,md}.

Usage : python dev/scripts/compare_models.py
"""

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models_factory import (
    SUPPORTED_MODELS,
    count_parameters,
    create_model,
    get_family,
)

DEFAULT_BENCHMARK_ROOT = Path("dev/outputs/model_benchmark")
DEFAULT_CONDITIONS = [
    "clean_test",
    "low_brightness_level_3",
    "gaussian_blur_level_3",
    "downsample_upsample_level_3",
    "smartphone_low_light",
    "messaging_recompression",
    "low_contrast_level_2",
    "plantdoc",
]


def read_metrics(eval_dir):
    f = eval_dir / "eval_results.json"
    if not f.exists():
        return None
    with open(f, "r", encoding="utf-8") as fh:
        return json.load(fh)


def read_training_seconds(model_root):
    summ = model_root / "training_summary.json"
    if not summ.exists():
        return None
    with open(summ, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("total_time_seconds")


def main():
    parser = argparse.ArgumentParser(
        description="Agrège les résultats du benchmark inter-modèles.",
    )
    parser.add_argument(
        "--benchmark-root", type=str, default=str(DEFAULT_BENCHMARK_ROOT),
    )
    parser.add_argument(
        "--conditions", type=str, nargs="+", default=DEFAULT_CONDITIONS,
    )
    args = parser.parse_args()

    bench_root = Path(args.benchmark_root)
    out_dir = bench_root / "comparison"
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []

    for model_name in SUPPORTED_MODELS:
        model_root = bench_root / model_name

        try:
            with torch.no_grad():
                model = create_model(model_name, num_classes=10, pretrained=False)
            n_params = count_parameters(model)
        except Exception as exc:
            print(f"[{model_name}] count_parameters indisponible : {exc}")
            n_params = None
        family = get_family(model_name)
        train_s = read_training_seconds(model_root)

        per_condition = {}
        executed = False

        for cond in args.conditions:
            data = read_metrics(model_root / cond)
            if data is None:
                per_condition[cond] = {"status": "manquant"}
                continue
            executed = True
            per_condition[cond] = {
                "status": "ok",
                "accuracy": data["metrics"]["accuracy"],
                "precision_macro": data["metrics"]["precision_macro"],
                "recall_macro": data["metrics"]["recall_macro"],
                "f1_macro": data["metrics"]["f1_macro"],
            }

        clean = per_condition.get("clean_test", {})
        plantdoc = per_condition.get("plantdoc", {})

        rows.append({
            "model_name": model_name,
            "family": family,
            "num_params": n_params,
            "training_seconds": train_s,
            "executed": executed,
            "clean_accuracy": clean.get("accuracy") if clean.get("status") == "ok" else None,
            "clean_f1_macro": clean.get("f1_macro") if clean.get("status") == "ok" else None,
            "plantdoc_accuracy": plantdoc.get("accuracy") if plantdoc.get("status") == "ok" else None,
            "plantdoc_f1_macro": plantdoc.get("f1_macro") if plantdoc.get("status") == "ok" else None,
            "per_condition": per_condition,
        })

    aggregate = {
        "timestamp": datetime.now().isoformat(),
        "benchmark_root": str(bench_root),
        "conditions": list(args.conditions),
        "rows": rows,
    }
    with open(out_dir / "model_comparison.json", "w", encoding="utf-8") as f:
        json.dump(aggregate, f, indent=2, ensure_ascii=False)

    csv_fields = [
        "model_name", "family", "num_params", "training_seconds",
        "executed", "clean_accuracy", "clean_f1_macro",
        "plantdoc_accuracy", "plantdoc_f1_macro",
    ]
    csv_fields += [f"f1_{cond}" for cond in args.conditions]
    with open(out_dir / "model_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in rows:
            row = {k: r.get(k) for k in csv_fields if k in r}
            for cond in args.conditions:
                v = r["per_condition"].get(cond, {})
                row[f"f1_{cond}"] = v.get("f1_macro") if v.get("status") == "ok" else ""
            w.writerow(row)

    md_path = out_dir / "model_comparison.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Comparaison inter-architectures (benchmark vision)\n\n")
        f.write(f"- **Date** : {aggregate['timestamp']}\n")
        f.write(f"- **Racine** : `{bench_root}`\n")
        f.write(
            "- Tableau **partiel** : les lignes marquées `manquant` "
            "correspondent à des runs non encore exécutés sur cette "
            "machine.\n\n",
        )
        f.write("## Synthèse\n\n")
        f.write(
            "| Modèle | Famille | # params | Temps train (s) | "
            "Acc clean | F1 clean | F1 PlantDoc |\n",
        )
        f.write("|---|---|---:|---:|---:|---:|---:|\n")
        for r in rows:
            params_str = (
                f"{r['num_params'] / 1e6:.2f} M" if r["num_params"] else "?"
            )
            train_str = (
                f"{r['training_seconds']:.0f}"
                if r["training_seconds"] is not None else "—"
            )
            clean_acc = (
                f"{r['clean_accuracy']:.4f}"
                if r["clean_accuracy"] is not None else "—"
            )
            clean_f1 = (
                f"{r['clean_f1_macro']:.4f}"
                if r["clean_f1_macro"] is not None else "—"
            )
            pd_f1 = (
                f"{r['plantdoc_f1_macro']:.4f}"
                if r["plantdoc_f1_macro"] is not None else "—"
            )
            f.write(
                f"| {r['model_name']} | {r['family']} | {params_str} | "
                f"{train_str} | {clean_acc} | {clean_f1} | {pd_f1} |\n",
            )

        f.write("\n## F1 macro par condition\n\n")
        cond_header = " | ".join(args.conditions)
        sep = " | ".join(["---:"] * len(args.conditions))
        f.write(f"| Modèle | {cond_header} |\n")
        f.write(f"|---| {sep} |\n")
        for r in rows:
            cells = []
            for cond in args.conditions:
                v = r["per_condition"].get(cond, {})
                if v.get("status") == "ok":
                    cells.append(f"{v['f1_macro']:.4f}")
                else:
                    cells.append("manquant")
            f.write(f"| {r['model_name']} | " + " | ".join(cells) + " |\n")

        f.write(
            "\n## Lecture\n\n"
            "- *clean_test* : test PlantVillage propre (in-distribution).\n"
            "- *low_brightness_level_3*, *gaussian_blur_level_3*, "
            "*downsample_upsample_level_3*, *low_contrast_level_2* : "
            "altérations individuelles parmi les plus destructrices "
            "identifiées sur ResNet18.\n"
            "- *smartphone_low_light*, *messaging_recompression* : "
            "profils composites simulant des cas d'usage réalistes.\n"
            "- *plantdoc* : validation externe, mêmes 8 classes communes "
            "qu'avec ResNet18.\n",
        )

    print(f"Sorties : {out_dir}/")
    print("  model_comparison.json")
    print("  model_comparison.csv")
    print("  model_comparison.md")


if __name__ == "__main__":
    main()
