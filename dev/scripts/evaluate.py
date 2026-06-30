"""Évalue un modèle CNN sur un jeu de test ImageFolder.

Sorties : eval_results.json, eval_report.md, confusion_matrix.png/.csv

Usage : python dev/scripts/evaluate.py --model <pth> --test-dir <dir> --output-dir <dir>
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.evaluation import evaluate_and_save


def main():
    parser = argparse.ArgumentParser(
        description="Évalue un modèle sur un jeu de test ImageFolder.",
    )
    parser.add_argument("--model", type=str, required=True)
    parser.add_argument("--test-dir", type=str, required=True)
    parser.add_argument("--output-dir", type=str, required=True)
    parser.add_argument("--num-classes", type=int, default=10)
    parser.add_argument("--image-size", type=int, default=224)
    parser.add_argument("--label", type=str, default="")
    parser.add_argument(
        "--model-name", type=str, default="resnet18",
        help=(
            "Nom du modèle (factory) ; par défaut resnet18 pour préserver "
            "la rétrocompatibilité."
        ),
    )
    args = parser.parse_args()

    metrics = evaluate_and_save(
        model_path=args.model,
        test_dir=args.test_dir,
        output_dir=args.output_dir,
        num_classes=args.num_classes,
        image_size=args.image_size,
        dataset_label=args.label,
        model_name=args.model_name,
    )

    print(f"Accuracy : {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision_macro']:.4f}")
    print(f"Recall   : {metrics['recall_macro']:.4f}")
    print(f"F1 macro : {metrics['f1_macro']:.4f}")
    print(f"\nRésultats sauvegardés dans {args.output_dir}/")


if __name__ == "__main__":
    main()
