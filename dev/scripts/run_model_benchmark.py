"""Pipeline complet (entraînement + évaluations) pour un modèle du benchmark.

Usage : python dev/scripts/run_model_benchmark.py --config dev/config/efficientnet_b0_baseline.yaml
"""

import argparse
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import yaml

DEFAULT_DEGRADED_SUBSETS = [
    "low_brightness_level_3",
    "gaussian_blur_level_3",
    "downsample_upsample_level_3",
    "smartphone_low_light",
    "messaging_recompression",
    "low_contrast_level_2",
]


def run(cmd):
    print("\n>>> " + " ".join(cmd))
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Pipeline complet pour un modèle du benchmark "
            "inter-architectures."
        ),
    )
    parser.add_argument("--config", type=str, required=True)
    parser.add_argument(
        "--altered-root", type=str,
        default="dev/data/plantvillage/altered/test",
    )
    parser.add_argument(
        "--skip-train", action="store_true",
        help="Saute l'entraînement (suppose best_model.pth déjà présent).",
    )
    parser.add_argument(
        "--reuse-existing-model", type=str, default="",
        help=(
            "Copie/symlinke un best_model.pth existant dans le répertoire de "
            "sortie du benchmark, sans entraîner. Cas typique : ResNet18."
        ),
    )
    parser.add_argument(
        "--degraded-subsets", type=str, nargs="+",
        default=DEFAULT_DEGRADED_SUBSETS,
        help="Liste des conditions dégradées à évaluer.",
    )
    parser.add_argument(
        "--skip-plantdoc", action="store_true",
        help="Désactive l'évaluation PlantDoc (cas debug).",
    )
    args = parser.parse_args()

    config_path = Path(args.config)
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    model_name = config["model_name"]
    num_classes = config["data"]["num_classes"]
    image_size = config["data"]["image_size"]
    splits_dir = Path(config["data"]["splits_dir"])
    output_dir = Path(config["output"]["dir"])
    output_dir.mkdir(parents=True, exist_ok=True)

    scripts_dir = Path(__file__).resolve().parent
    train_script = scripts_dir / "train_model.py"
    eval_script = scripts_dir / "evaluate_model.py"
    plantdoc_script = scripts_dir / "evaluate_plantdoc.py"

    train_summary_path = output_dir / "training_summary.json"
    best_model_path = output_dir / "best_model.pth"

    train_started = None
    train_ended = None

    if args.reuse_existing_model:
        src = Path(args.reuse_existing_model)
        if not src.exists():
            sys.exit(f"Modèle source introuvable : {src}")
        if best_model_path.resolve() != src.resolve():
            shutil.copy2(src, best_model_path)
            print(f"Modèle copié depuis {src} vers {best_model_path}")
        sibling_summary = src.parent / "training_summary.json"
        if (
            sibling_summary.exists()
            and not train_summary_path.exists()
        ):
            shutil.copy2(sibling_summary, train_summary_path)
            print(f"training_summary.json copié depuis {sibling_summary}")
    elif args.skip_train:
        if not best_model_path.exists():
            sys.exit(
                f"--skip-train demandé mais aucun {best_model_path}. "
                f"Entraîner d'abord ou utiliser --reuse-existing-model.",
            )
    else:
        train_started = time.time()
        run([
            sys.executable, str(train_script),
            "--config", str(config_path),
        ])
        train_ended = time.time()

    eval_records = []

    def evaluate_one(label: str, test_dir: str) -> None:
        sub_out = output_dir / label
        sub_out.mkdir(parents=True, exist_ok=True)
        run([
            sys.executable, str(eval_script),
            "--model-name", model_name,
            "--model-path", str(best_model_path),
            "--test-dir", test_dir,
            "--output-dir", str(sub_out),
            "--num-classes", str(num_classes),
            "--image-size", str(image_size),
            "--label", label,
        ])
        with open(sub_out / "eval_results.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        eval_records.append({
            "condition": label,
            "test_dir": test_dir,
            **data["metrics"],
        })

    evaluate_one("clean_test", str(splits_dir / "test"))

    altered_root = Path(args.altered_root)
    for cond in args.degraded_subsets:
        cond_dir = altered_root / cond
        if not cond_dir.exists():
            print(f"ATTENTION : condition absente, ignorée : {cond_dir}")
            continue
        evaluate_one(cond, str(cond_dir))

    if not args.skip_plantdoc:
        pd_out = output_dir / "plantdoc"
        pd_out.mkdir(parents=True, exist_ok=True)
        run([
            sys.executable, str(plantdoc_script),
            "--config", str(config_path),
            "--model-name", model_name,
            "--model-path", str(best_model_path),
            "--output-dir", str(pd_out),
        ])
        with open(pd_out / "eval_results.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        eval_records.append({
            "condition": "plantdoc",
            "test_dir": data["test_dir"],
            **data["metrics"],
        })

    summary = {
        "timestamp": datetime.now().isoformat(),
        "model_name": model_name,
        "config": str(config_path),
        "output_dir": str(output_dir),
        "best_model_path": str(best_model_path),
        "training_seconds": (
            round(train_ended - train_started, 1)
            if train_started and train_ended else None
        ),
        "evaluations": eval_records,
    }
    with open(output_dir / "benchmark_run.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print(f"\nBenchmark de {model_name} terminé. Résumé : {output_dir}/benchmark_run.json")


if __name__ == "__main__":
    main()
