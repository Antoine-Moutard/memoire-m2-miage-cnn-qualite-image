"""Génère les jeux de test dégradés à partir de dev/config/degradations.yaml.

Lit la config, applique chaque dégradation activée aux images source et
sauvegarde le résultat dans dev/data/plantvillage/altered/test/.

Usage : python dev/scripts/generate_degraded_tests.py --source-dir dev/data/plantvillage/raw --seed 42
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import yaml
from PIL import Image
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).parent))
from degradations import apply_composite, apply_degradation

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff"}
SAVE_QUALITY = 95


def load_config(config_path: str) -> dict:
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def collect_images(source_dir):
    """Retourne {nom_classe: [chemins_images]} trié par classe."""
    images_by_class = {}
    for class_dir in sorted(source_dir.iterdir()):
        if not class_dir.is_dir():
            continue
        images = sorted(
            p for p in class_dir.iterdir()
            if p.suffix.lower() in IMAGE_EXTENSIONS
        )
        if images:
            images_by_class[class_dir.name] = images
    return images_by_class


def process_variant(images_by_class, variant_dir, transform_fn, desc):
    """Applique *transform_fn* à chaque image et sauvegarde le résultat.

    Retourne le nombre d'images traitées.
    """
    count = 0
    all_items = [
        (cls, path)
        for cls, paths in images_by_class.items()
        for path in paths
    ]
    for cls, img_path in tqdm(all_items, desc=desc, unit="img"):
        out_dir = variant_dir / cls
        out_dir.mkdir(parents=True, exist_ok=True)

        img = Image.open(img_path).convert("RGB")
        degraded = transform_fn(img)
        out_path = out_dir / f"{img_path.stem}.jpg"
        degraded.save(out_path, format="JPEG", quality=SAVE_QUALITY)
        count += 1
    return count


def build_report_header(args, images_by_class: dict) -> dict:
    return {
        "timestamp": datetime.now().isoformat(),
        "seed": args.seed,
        "source_dir": str(args.source_dir),
        "output_dir": str(args.output_dir),
        "config": str(args.config),
        "save_quality": SAVE_QUALITY,
        "n_classes": len(images_by_class),
        "n_source_images": sum(len(v) for v in images_by_class.values()),
        "classes": {n: len(p) for n, p in images_by_class.items()},
        "variants": [],
    }


def write_reports(report: dict, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    json_path = output_dir / "generation_report.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    md_path = output_dir / "generation_report.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Rapport de génération des tests dégradés\n\n")
        f.write(f"- **Date** : {report['timestamp']}\n")
        f.write(f"- **Seed** : {report['seed']}\n")
        f.write(f"- **Source** : `{report['source_dir']}`\n")
        f.write(f"- **Config** : `{report['config']}`\n")
        f.write(f"- **Qualité JPEG de sauvegarde** : {report['save_quality']}\n")
        f.write(f"- **Classes** : {report['n_classes']}\n")
        f.write(f"- **Images source** : {report['n_source_images']}\n\n")

        f.write("## Variantes générées\n\n")
        f.write("| Famille | Dégradation | Niveau | Paramètre | Images |\n")
        f.write("|---------|-------------|--------|-----------|--------|\n")
        for v in report["variants"]:
            if "level" in v:
                f.write(
                    f"| {v['family']} | {v['name']} | "
                    f"{v['level']} | {v['param_value']} | "
                    f"{v['n_images']} |\n"
                )
            else:
                comps = ", ".join(
                    f"{k}={v2}" for k, v2 in v.get("components", {}).items()
                )
                f.write(
                    f"| composite | {v['name']} | - | "
                    f"{comps} | {v['n_images']} |\n"
                )

        total = sum(v["n_images"] for v in report["variants"])
        n_variants = len(report["variants"])
        f.write(
            f"\n**Total : {total} images générées "
            f"en {n_variants} variantes.**\n"
        )

    print(f"\nRapport JSON : {json_path}")
    print(f"Rapport MD   : {md_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Génère les jeux de test dégradés.",
    )
    parser.add_argument(
        "--source-dir", type=str, required=True,
        help="Répertoire des images de test (un sous-dossier par classe).",
    )
    parser.add_argument(
        "--output-dir", type=str,
        default="dev/data/plantvillage/altered/test",
        help="Répertoire de sortie.",
    )
    parser.add_argument(
        "--config", type=str,
        default="dev/config/degradations.yaml",
        help="Fichier de configuration des dégradations.",
    )
    parser.add_argument(
        "--seed", type=int, default=42,
        help="Graine aléatoire pour la reproductibilité.",
    )
    args = parser.parse_args()

    source_dir = Path(args.source_dir)
    output_dir = Path(args.output_dir)

    if not source_dir.exists():
        print(f"Erreur : répertoire source introuvable : {source_dir}")
        sys.exit(1)

    config = load_config(args.config)
    images_by_class = collect_images(source_dir)
    total_images = sum(len(v) for v in images_by_class.values())

    if total_images == 0:
        print(f"Erreur : aucune image trouvée dans {source_dir}")
        sys.exit(1)

    print(f"Source   : {source_dir}")
    print(f"Classes  : {len(images_by_class)}")
    print(f"Images   : {total_images}")
    print(f"Seed     : {args.seed}")
    print(f"Sortie   : {output_dir}")
    print()

    report = build_report_header(args, images_by_class)
    master_rng = np.random.default_rng(args.seed)

    # --- Dégradations individuelles ---
    degradation_families = config.get("degradations", {})

    for family_name, deg_list in degradation_families.items():
        if family_name == "composite_profiles":
            continue

        for deg_def in deg_list:
            if not deg_def.get("enabled", False):
                continue

            deg_name = deg_def["name"]
            levels = deg_def.get("levels", [])

            for level_idx, level_value in enumerate(levels, start=1):
                variant_rng = np.random.default_rng(
                    master_rng.integers(0, 2**31)
                )
                variant_name = f"{deg_name}_level_{level_idx}"
                variant_dir = output_dir / variant_name

                desc = f"{deg_name} L{level_idx} ({level_value})"

                def make_transform(name, val, rng):
                    def transform(img):
                        return apply_degradation(img, name, val, rng=rng)
                    return transform

                n = process_variant(
                    images_by_class, variant_dir,
                    make_transform(deg_name, level_value, variant_rng),
                    desc,
                )

                report["variants"].append({
                    "family": family_name,
                    "name": deg_name,
                    "level": level_idx,
                    "param_value": level_value,
                    "n_images": n,
                    "dir": variant_name,
                })

    # --- Profils composites ---
    composite_list = degradation_families.get("composite_profiles", [])

    for profile in composite_list:
        if not profile.get("enabled", False):
            continue

        profile_name = profile["name"]
        components = profile["components"]
        variant_rng = np.random.default_rng(master_rng.integers(0, 2**31))
        variant_dir = output_dir / profile_name

        def make_composite_transform(comps, rng):
            def transform(img):
                return apply_composite(img, comps, rng=rng)
            return transform

        n = process_variant(
            images_by_class, variant_dir,
            make_composite_transform(components, variant_rng),
            profile_name,
        )

        report["variants"].append({
            "family": "composite",
            "name": profile_name,
            "components": components,
            "n_images": n,
            "dir": profile_name,
        })

    # --- Rapport ---
    total_generated = sum(v["n_images"] for v in report["variants"])
    n_variants = len(report["variants"])
    print(f"\nTerminé : {total_generated} images en {n_variants} variantes.")

    write_reports(report, output_dir)


if __name__ == "__main__":
    main()
