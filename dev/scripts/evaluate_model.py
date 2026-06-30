"""Évalue un modèle du benchmark inter-architectures sur un jeu ImageFolder.

Usage : python dev/scripts/evaluate_model.py --model-name efficientnet_b0 --model-path <pth> --test-dir <dir> --output-dir <dir>
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.evaluation import evaluate_and_save
from src.models_factory import SUPPORTED_MODELS


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Évalue un modèle entraîné sur un répertoire ImageFolder "
            "(benchmark inter-architectures)."
        ),
    )
    parser.add_argument(
        "--model-name", type=str, required=True, choices=list(SUPPORTED_MODELS),
        help="Nom du modèle (factory).",
    )
    parser.add_argument("--model-path", type=str, required=True)
    parser.add_argument("--test-dir", type=str, required=True)
    parser.add_argument("--output-dir", type=str, required=True)
    parser.add_argument("--num-classes", type=int, default=10)
    parser.add_argument("--image-size", type=int, default=224)
    parser.add_argument("--label", type=str, default="")
    args = parser.parse_args()

    metrics = evaluate_and_save(
        model_path=args.model_path,
        test_dir=args.test_dir,
        output_dir=args.output_dir,
        num_classes=args.num_classes,
        image_size=args.image_size,
        dataset_label=args.label,
        model_name=args.model_name,
    )

    print(f"[{args.model_name}] {args.label or args.test_dir}")
    print(f"  accuracy : {metrics['accuracy']:.4f}")
    print(f"  f1_macro : {metrics['f1_macro']:.4f}")


if __name__ == "__main__":
    main()
