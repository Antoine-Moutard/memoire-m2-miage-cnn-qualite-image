"""Compare la baseline et le modèle robustifié sur test propre, jeux dégradés et PlantDoc.

Usage : python dev/scripts/compare_baseline_vs_robust.py --baseline-config dev/config/baseline.yaml --robust-config dev/config/resnet18_robust_augmented.yaml
"""

import argparse
import csv
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

# Noms de dossiers = ceux générés par generate_degraded_tests.py
DEFAULT_DEGRADED_SUBSETS = [
    "low_brightness_level_3",
    "gaussian_blur_level_3",
    "downsample_upsample_level_3",
    "smartphone_low_light",
    "messaging_recompression",
    "low_contrast_level_2",
]


def load_metrics(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["metrics"]


def run_evaluate_py(
    model_path: str,
    test_dir: str,
    output_dir: str,
    num_classes: int,
    image_size: int,
    label: str,
):
    cmd = [
        sys.executable,
        str(Path(__file__).parent / "evaluate.py"),
        "--model", model_path,
        "--test-dir", test_dir,
        "--output-dir", output_dir,
        "--num-classes", str(num_classes),
        "--image-size", str(image_size),
        "--label", label,
    ]
    subprocess.run(cmd, check=True)


def run_evaluate_plantdoc(
    model_path: str,
    output_dir: str,
    config_path: str,
):
    cmd = [
        sys.executable,
        str(Path(__file__).parent / "evaluate_plantdoc.py"),
        "--config", config_path,
        "--model-path", model_path,
        "--output-dir", output_dir,
    ]
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(
        description="Compare baseline vs robust sur propre, dégradés, PlantDoc.",
    )
    parser.add_argument(
        "--baseline-config", type=str, default="dev/config/baseline.yaml",
    )
    parser.add_argument(
        "--robust-config", type=str,
        default="dev/config/resnet18_robust_augmented.yaml",
    )
    parser.add_argument(
        "--altered-root", type=str,
        default="dev/data/plantvillage/altered/test",
    )
    args = parser.parse_args()

    with open(args.baseline_config, "r", encoding="utf-8") as f:
        cfg_b = yaml.safe_load(f)
    with open(args.robust_config, "r", encoding="utf-8") as f:
        cfg_r = yaml.safe_load(f)

    baseline_model = str(Path(cfg_b["output"]["dir"]) / "best_model.pth")
    robust_model = str(Path(cfg_r["output"]["dir"]) / "best_model.pth")

    if not Path(baseline_model).exists():
        print(f"Erreur : modele baseline introuvable : {baseline_model}")
        sys.exit(1)
    if not Path(robust_model).exists():
        print(f"Erreur : modele robuste introuvable : {robust_model}")
        sys.exit(1)

    num_classes = cfg_b["data"]["num_classes"]
    image_size = cfg_b["data"]["image_size"]
    splits_dir = Path(cfg_b["data"]["splits_dir"])
    altered_root = Path(args.altered_root)
    out_root = Path("dev/outputs/comparison")
    out_root.mkdir(parents=True, exist_ok=True)

    clean_dir = str(splits_dir / "test")

    conditions = [("clean_test", clean_dir)]
    for name in DEFAULT_DEGRADED_SUBSETS:
        p = altered_root / name
        if not p.exists():
            print(f"ATTENTION: jeu degrade absent, ignore : {p}")
            continue
        conditions.append((name, str(p)))

    rows = []

    for tag, model_path, cfg_path in [
        ("baseline", baseline_model, args.baseline_config),
        ("robust", robust_model, args.robust_config),
    ]:
        for cond_name, test_dir in conditions:
            eval_out = out_root / tag / cond_name
            eval_out.mkdir(parents=True, exist_ok=True)
            print(f"\n>>> [{tag}] {cond_name}")
            run_evaluate_py(
                model_path=model_path,
                test_dir=test_dir,
                output_dir=str(eval_out),
                num_classes=num_classes,
                image_size=image_size,
                label=f"{tag}_{cond_name}",
            )
            m = load_metrics(eval_out / "eval_results.json")
            rows.append({
                "model": tag,
                "condition": cond_name,
                "accuracy": m["accuracy"],
                "precision_macro": m["precision_macro"],
                "recall_macro": m["recall_macro"],
                "f1_macro": m["f1_macro"],
            })

    for tag, model_path in [
        ("baseline", baseline_model),
        ("robust", robust_model),
    ]:
        pd_out = out_root / tag / "plantdoc"
        pd_out.mkdir(parents=True, exist_ok=True)
        cfg_ref = args.robust_config if tag == "robust" else args.baseline_config
        print(f"\n>>> [{tag}] plantdoc")
        run_evaluate_plantdoc(
            model_path=model_path,
            output_dir=str(pd_out),
            config_path=cfg_ref,
        )
        m = load_metrics(pd_out / "eval_results.json")
        rows.append({
            "model": tag,
            "condition": "plantdoc",
            "accuracy": m["accuracy"],
            "precision_macro": m["precision_macro"],
            "recall_macro": m["recall_macro"],
            "f1_macro": m["f1_macro"],
        })

    baseline_clean = next(
        (r for r in rows
         if r["model"] == "baseline" and r["condition"] == "clean_test"),
    )
    b_acc = baseline_clean["accuracy"]
    b_f1 = baseline_clean["f1_macro"]

    enriched = []
    for r in rows:
        base_row = next(
            (x for x in rows
             if x["model"] == "baseline" and x["condition"] == r["condition"]),
        )
        if r["model"] == "robust":
            d_rb_acc = round(r["accuracy"] - base_row["accuracy"], 5)
            d_rb_f1 = round(r["f1_macro"] - base_row["f1_macro"], 5)
        else:
            d_rb_acc = 0.0
            d_rb_f1 = 0.0
        enriched.append({
            **r,
            "delta_acc_vs_clean_baseline": round(r["accuracy"] - b_acc, 5),
            "delta_f1_vs_clean_baseline": round(r["f1_macro"] - b_f1, 5),
            "delta_acc_robust_minus_baseline": d_rb_acc,
            "delta_f1_robust_minus_baseline": d_rb_f1,
        })

    ts = datetime.now().isoformat()
    json_path = out_root / "baseline_vs_robust.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"timestamp": ts, "rows": enriched}, f, indent=2)

    csv_path = out_root / "baseline_vs_robust.csv"
    fieldnames = [
        "model", "condition", "accuracy", "precision_macro", "recall_macro",
        "f1_macro", "delta_acc_vs_clean_baseline", "delta_f1_vs_clean_baseline",
        "delta_acc_robust_minus_baseline", "delta_f1_robust_minus_baseline",
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(enriched)

    md_path = out_root / "baseline_vs_robust.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Comparaison baseline vs robust (augmentation ciblee)\n\n")
        f.write(f"- **Date** : {ts}\n")
        f.write(f"- **Baseline** : `{baseline_model}`\n")
        f.write(f"- **Robuste** : `{robust_model}`\n\n")
        f.write(
            "| Modele | Condition | Acc | P macro | R macro | F1 macro | "
            "dAcc vs clean (ref) | dF1 vs clean (ref) | dAcc robust-base | "
            "dF1 robust-base |\n",
        )
        f.write("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")
        for r in enriched:
            f.write(
                f"| {r['model']} | {r['condition']} | {r['accuracy']:.4f} | "
                f"{r['precision_macro']:.4f} | {r['recall_macro']:.4f} | "
                f"{r['f1_macro']:.4f} | {r['delta_acc_vs_clean_baseline']:+.4f} | "
                f"{r['delta_f1_vs_clean_baseline']:+.4f} | "
                f"{r['delta_acc_robust_minus_baseline']:+.4f} | "
                f"{r['delta_f1_robust_minus_baseline']:+.4f} |\n",
            )

    print(f"\nTableaux : {csv_path}, {md_path}, {json_path}")


if __name__ == "__main__":
    main()
