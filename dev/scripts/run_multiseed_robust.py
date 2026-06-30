"""Validation multi-seed du modèle robustifié (entraînement + évaluation par graine).

Usage : python dev/scripts/run_multiseed_robust.py --config dev/config/resnet18_robust_augmented.yaml --seeds 42,123,999
"""

import argparse
import json
import statistics
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

CRITICAL_DEGRADED = [
    "low_brightness_level_3",
    "gaussian_blur_level_3",
    "smartphone_low_light",
]


def run_cmd(args_list):
    subprocess.run(args_list, check=True)


def main():
    parser = argparse.ArgumentParser(description="Multi-seed robust training + eval sous-ensemble.")
    parser.add_argument(
        "--config", type=str, default="dev/config/resnet18_robust_augmented.yaml",
    )
    parser.add_argument(
        "--seeds", type=str, default="42,123,999",
        help="Liste de graines separees par des virgules.",
    )
    parser.add_argument(
        "--skip-train", action="store_true",
        help="Ne re-entraine pas ; suppose les dossiers deja presents.",
    )
    args = parser.parse_args()

    seeds = [int(s.strip()) for s in args.seeds.split(",") if s.strip()]
    root = Path("dev/outputs/multiseed_robust")
    root.mkdir(parents=True, exist_ok=True)

    with open(args.config, "r", encoding="utf-8") as f:
        base_cfg = yaml.safe_load(f)
    base_out = Path(base_cfg["output"]["dir"]).name

    script_train = Path(__file__).parent / "train_baseline.py"

    per_seed_records = []

    for seed in seeds:
        out_dir = root / f"{base_out}_seed{seed}"
        if not args.skip_train:
            run_cmd([
                sys.executable, "-u", str(script_train),
                "--config", args.config,
                "--seed", str(seed),
                "--output-dir", str(out_dir),
            ])

        robust_cfg_path = root / f"config_robust_seed{seed}.yaml"
        cfg = dict(base_cfg)
        cfg["training"] = dict(cfg["training"])
        cfg["training"]["seed"] = seed
        cfg["output"] = {"dir": str(out_dir)}
        with open(robust_cfg_path, "w", encoding="utf-8") as f:
            yaml.dump(cfg, f, default_flow_style=False, allow_unicode=True)

        # Evaluations legeres : reutiliser evaluate.py / evaluate_plantdoc
        eval_root = out_dir / "multiseed_eval"
        eval_root.mkdir(parents=True, exist_ok=True)
        model_p = out_dir / "best_model.pth"
        if not model_p.exists():
            print(f"ATTENTION: pas de poids pour seed {seed}, skip eval.")
            continue

        splits = Path(base_cfg["data"]["splits_dir"])
        altered = Path("dev/data/plantvillage/altered/test")
        nc = base_cfg["data"]["num_classes"]
        im = base_cfg["data"]["image_size"]

        metrics_by_cond = {}

        for name, tdir in [("clean_test", splits / "test")]:
            o = eval_root / name
            run_cmd([
                sys.executable, str(Path(__file__).parent / "evaluate.py"),
                "--model", str(model_p),
                "--test-dir", str(tdir),
                "--output-dir", str(o),
                "--num-classes", str(nc),
                "--image-size", str(im),
                "--label", f"seed{seed}_{name}",
            ])
            with open(o / "eval_results.json", "r", encoding="utf-8") as f:
                metrics_by_cond[name] = json.load(f)["metrics"]

        for dname in CRITICAL_DEGRADED:
            tdir = altered / dname
            if not tdir.exists():
                continue
            o = eval_root / dname
            run_cmd([
                sys.executable, str(Path(__file__).parent / "evaluate.py"),
                "--model", str(model_p),
                "--test-dir", str(tdir),
                "--output-dir", str(o),
                "--num-classes", str(nc),
                "--image-size", str(im),
                "--label", f"seed{seed}_{dname}",
            ])
            with open(o / "eval_results.json", "r", encoding="utf-8") as f:
                metrics_by_cond[dname] = json.load(f)["metrics"]

        pd_o = eval_root / "plantdoc"
        run_cmd([
            sys.executable, str(Path(__file__).parent / "evaluate_plantdoc.py"),
            "--config", str(robust_cfg_path),
            "--model-path", str(model_p),
            "--output-dir", str(pd_o),
        ])
        with open(pd_o / "eval_results.json", "r", encoding="utf-8") as f:
            metrics_by_cond["plantdoc"] = json.load(f)["metrics"]

        per_seed_records.append({"seed": seed, "metrics_by_condition": metrics_by_cond})

    # Agregation
    all_conditions = set()
    for rec in per_seed_records:
        all_conditions.update(rec["metrics_by_condition"].keys())

    summary = {"timestamp": datetime.now().isoformat(), "seeds": seeds, "by_condition": {}}
    for cond in sorted(all_conditions):
        accs, f1s = [], []
        for rec in per_seed_records:
            m = rec["metrics_by_condition"].get(cond)
            if not m:
                continue
            accs.append(m["accuracy"])
            f1s.append(m["f1_macro"])
        if len(accs) < 2:
            summary["by_condition"][cond] = {
                "n": len(accs),
                "accuracy_mean": accs[0] if accs else None,
                "f1_macro_mean": f1s[0] if f1s else None,
            }
        else:
            summary["by_condition"][cond] = {
                "n": len(accs),
                "accuracy_mean": round(statistics.mean(accs), 5),
                "accuracy_stdev": round(statistics.stdev(accs), 5) if len(accs) > 1 else 0.0,
                "f1_macro_mean": round(statistics.mean(f1s), 5),
                "f1_macro_stdev": round(statistics.stdev(f1s), 5) if len(f1s) > 1 else 0.0,
            }

    with open(root / "summary.json", "w", encoding="utf-8") as f:
        json.dump(
            {"per_seed": per_seed_records, "aggregate": summary},
            f, indent=2, ensure_ascii=False,
        )

    with open(root / "summary.md", "w", encoding="utf-8") as f:
        f.write("# Multi-seed — modele robuste (sous-ensemble)\n\n")
        f.write(f"- **Date** : {summary['timestamp']}\n")
        f.write(f"- **Graines** : {seeds}\n\n")
        f.write("| Condition | n | Acc moy. | Acc std | F1 moy. | F1 std |\n")
        f.write("|---|---:|---:|---:|---:|---:|\n")
        for cond, agg in summary["by_condition"].items():
            f.write(
                f"| {cond} | {agg['n']} | "
                f"{agg.get('accuracy_mean', '—')} | "
                f"{agg.get('accuracy_stdev', '—')} | "
                f"{agg.get('f1_macro_mean', '—')} | "
                f"{agg.get('f1_macro_stdev', '—')} |\n",
            )

    print(f"Resume : {root / 'summary.md'}")


if __name__ == "__main__":
    main()
