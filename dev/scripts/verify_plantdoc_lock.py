"""Vérifie la cohérence du sous-ensemble PlantDoc filtré (effectifs, structure, indices).

Retourne 0 si OK, 1 en cas d'anomalie.

Usage : python dev/scripts/verify_plantdoc_lock.py
"""

import json
import sys
from pathlib import Path

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"}

EXPECTED_ORDER = [
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

EMPTY_OK = {
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
}


def count_images(class_dir: Path) -> int:
    if not class_dir.is_dir():
        return -1
    n = 0
    for p in class_dir.iterdir():
        if p.is_file() and p.suffix.lower() in IMAGE_EXT:
            n += 1
    return n


def main() -> int:
    filtered = Path("dev/data/plantdoc/filtered")
    report_path = filtered / "preparation_report.json"

    if not report_path.exists():
        print("ERREUR: preparation_report.json introuvable.", file=sys.stderr)
        return 1

    with open(report_path, "r", encoding="utf-8") as f:
        report = json.load(f)

    subdirs = sorted(
        [p.name for p in filtered.iterdir() if p.is_dir()],
    )
    if subdirs != EXPECTED_ORDER:
        print(
            "ERREUR: ordre ou liste des dossiers de classes != attendu.",
            file=sys.stderr,
        )
        print(f"  Trouvé : {subdirs}", file=sys.stderr)
        print(f"  Attendu: {EXPECTED_ORDER}", file=sys.stderr)
        return 1

    disk_counts = {}
    for name in EXPECTED_ORDER:
        disk_counts[name] = count_images(filtered / name)

    per_class = report.get("per_class", {})
    total_disk = 0
    for name in EXPECTED_ORDER:
        n = disk_counts[name]
        if name in EMPTY_OK:
            if n != 0:
                print(
                    f"ERREUR: dossier {name} doit être vide, trouvé {n} images.",
                    file=sys.stderr,
                )
                return 1
            continue
        exp = per_class.get(name)
        if exp is None:
            print(f"ERREUR: {name} absent du rapport JSON.", file=sys.stderr)
            return 1
        if n != exp:
            print(
                f"ERREUR: {name} rapport={exp} disque={n}",
                file=sys.stderr,
            )
            return 1
        total_disk += n

    if total_disk != report.get("total_images"):
        print(
            f"ERREUR: total_images rapport={report.get('total_images')} "
            f"disque={total_disk}",
            file=sys.stderr,
        )
        return 1

    print("PlantDoc filtré : VERROUILLAGE OK")
    print(f"  Total images (8 classes) : {total_disk}")
    print(f"  Rapport : {report_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
