"""Prépare le sous-ensemble PlantDoc tomate pour la validation externe.

Fusionne train/test, renomme les classes selon la convention PlantVillage
et exclut les classes sans correspondance. Sortie : dev/data/plantdoc/filtered/.

Usage : python dev/scripts/prepare_plantdoc.py
"""

import csv
import json
import shutil
from datetime import datetime
from pathlib import Path

PLANTDOC_TO_PLANTVILLAGE = {
    "Tomato leaf bacterial spot": "Tomato___Bacterial_spot",
    "Tomato Early blight leaf": "Tomato___Early_blight",
    "Tomato leaf late blight": "Tomato___Late_blight",
    "Tomato mold leaf": "Tomato___Leaf_Mold",
    "Tomato Septoria leaf spot": "Tomato___Septoria_leaf_spot",
    "Tomato leaf yellow virus": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato leaf mosaic virus": "Tomato___Tomato_mosaic_virus",
    "Tomato leaf": "Tomato___healthy",
}

EXCLUDED = {
    "Tomato two spotted spider mites leaf": "2 images seulement (non significatif)",
}

ALL_PV_CLASSES = [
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

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff"}


def main():
    raw_dir = Path("dev/data/plantdoc/raw")
    filtered_dir = Path("dev/data/plantdoc/filtered")

    if filtered_dir.exists():
        shutil.rmtree(filtered_dir)

    for pv_class in ALL_PV_CLASSES:
        (filtered_dir / pv_class).mkdir(parents=True, exist_ok=True)

    stats = {}
    total = 0

    for source_split in ["train", "test"]:
        split_dir = raw_dir / source_split
        if not split_dir.exists():
            continue

        for pd_class_dir in sorted(split_dir.iterdir()):
            if not pd_class_dir.is_dir():
                continue

            pd_name = pd_class_dir.name

            if pd_name in EXCLUDED:
                print(f"  EXCLU: {pd_name} ({EXCLUDED[pd_name]})")
                continue

            if pd_name not in PLANTDOC_TO_PLANTVILLAGE:
                print(f"  IGNORE: {pd_name} (pas de correspondance)")
                continue

            pv_name = PLANTDOC_TO_PLANTVILLAGE[pd_name]
            dest_dir = filtered_dir / pv_name

            for img_path in pd_class_dir.iterdir():
                if img_path.suffix.lower() in IMAGE_EXTENSIONS:
                    dest = dest_dir / f"{source_split}_{img_path.name}"
                    shutil.copy2(img_path, dest)

                    stats.setdefault(pv_name, 0)
                    stats[pv_name] += 1
                    total += 1

    pv_only = [c for c in ALL_PV_CLASSES if c not in stats]

    print(f"\nPlantDoc filtré : {total} images, {len(stats)} classes communes")
    print(f"Classes PlantVillage sans correspondance : {pv_only}")
    for cls in sorted(stats):
        print(f"  {cls}: {stats[cls]}")

    report = {
        "timestamp": datetime.now().isoformat(),
        "source": str(raw_dir),
        "output": str(filtered_dir),
        "mapping": PLANTDOC_TO_PLANTVILLAGE,
        "excluded": EXCLUDED,
        "plantvillage_only": pv_only,
        "common_classes": len(stats),
        "total_images": total,
        "per_class": dict(sorted(stats.items())),
    }

    report_path = filtered_dir / "preparation_report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    md_path = filtered_dir / "preparation_report.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Préparation PlantDoc — validation externe\n\n")
        f.write(f"- **Date** : {report['timestamp']}\n")
        f.write(f"- **Images retenues** : {total}\n")
        f.write(f"- **Classes communes** : {len(stats)}\n\n")

        f.write("## Mapping des classes\n\n")
        f.write("| PlantDoc | PlantVillage | Images |\n")
        f.write("|----------|-------------|--------|\n")
        for pd_name, pv_name in sorted(
            PLANTDOC_TO_PLANTVILLAGE.items(), key=lambda x: x[1],
        ):
            count = stats.get(pv_name, 0)
            f.write(f"| {pd_name} | {pv_name} | {count} |\n")

        f.write("\n## Classes exclues\n\n")
        f.write("| Classe PlantDoc | Raison |\n")
        f.write("|----------------|--------|\n")
        for name, reason in EXCLUDED.items():
            f.write(f"| {name} | {reason} |\n")

        f.write("\n## Classes PlantVillage sans correspondance PlantDoc\n\n")
        for cls in pv_only:
            f.write(f"- {cls}\n")

    mapping_path = Path("dev/data/mappings/class_mapping_common_tomato.csv")
    with open(mapping_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["plantvillage_class", "plantdoc_class", "retained", "notes"])
        reverse = {v: k for k, v in PLANTDOC_TO_PLANTVILLAGE.items()}
        for pv_class in ALL_PV_CLASSES:
            if pv_class in reverse:
                pd_class = reverse[pv_class]
                count = stats.get(pv_class, 0)
                writer.writerow([pv_class, pd_class, "yes", f"{count} images"])
            elif pv_class in [
                "Tomato___Spider_mites Two-spotted_spider_mite",
            ]:
                writer.writerow([
                    pv_class,
                    "Tomato two spotted spider mites leaf",
                    "no",
                    "2 images seulement dans PlantDoc",
                ])
            else:
                writer.writerow([pv_class, "", "no", "Absent de PlantDoc"])

    print(f"\nRapport : {report_path}")
    print(f"Mapping : {mapping_path}")


if __name__ == "__main__":
    main()
