"""Entraîne un modèle du benchmark inter-architectures à partir d'une config YAML.

Usage : python dev/scripts/train_model.py --config dev/config/efficientnet_b0_baseline.yaml
"""

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models_factory import SUPPORTED_MODELS
from src.training import train_from_config


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Entraîne un modèle de classification d'images sur PlantVillage "
            "(benchmark inter-architectures)."
        ),
    )
    parser.add_argument(
        "--config", type=str, required=True,
        help="Fichier YAML décrivant le modèle et les hyperparamètres.",
    )
    parser.add_argument(
        "--seed", type=int, default=None,
        help="Surcharge la graine définie dans la config.",
    )
    parser.add_argument(
        "--output-dir", type=str, default=None,
        help="Surcharge le répertoire de sortie défini dans la config.",
    )
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    if "model_name" not in config:
        raise KeyError(
            f"La config {args.config} doit contenir le champ 'model_name'.",
        )
    if config["model_name"] not in SUPPORTED_MODELS:
        raise ValueError(
            f"Modèle non supporté : {config['model_name']!r}. "
            f"Choisir parmi {SUPPORTED_MODELS}.",
        )

    if args.output_dir:
        config["output"] = dict(config.get("output", {}))
        config["output"]["dir"] = args.output_dir

    train_from_config(config, seed=args.seed)


if __name__ == "__main__":
    main()
