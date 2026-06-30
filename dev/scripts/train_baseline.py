"""Entraîne la baseline ResNet18 sur PlantVillage tomate.

Usage : python dev/scripts/train_baseline.py --config dev/config/baseline.yaml
"""

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.training import train_from_config


def main():
    parser = argparse.ArgumentParser(
        description="Entraîne la baseline ResNet18 sur PlantVillage tomate.",
    )
    parser.add_argument(
        "--config", type=str, default="dev/config/baseline.yaml",
        help="Fichier de configuration YAML.",
    )
    parser.add_argument(
        "--seed", type=int, default=None,
        help="Surcharge la graine (ex. validation multi-seed).",
    )
    parser.add_argument(
        "--output-dir", type=str, default=None,
        help="Surcharge le répertoire de sortie des poids et journaux.",
    )
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    if args.output_dir:
        config["output"] = dict(config.get("output", {}))
        config["output"]["dir"] = args.output_dir

    train_from_config(config, seed=args.seed)


if __name__ == "__main__":
    main()
