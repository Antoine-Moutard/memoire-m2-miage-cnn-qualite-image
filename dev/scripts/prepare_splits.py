"""Sépare PlantVillage en train / val / test (stratifié, 70/15/15, graine fixée).

Sorties : copies ImageFolder dans splits/, manifeste CSV, rapport Markdown.

Usage : python dev/scripts/prepare_splits.py --source-dir dev/data/plantvillage/raw --seed 42
"""

import argparse
import csv
import shutil
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

from sklearn.model_selection import train_test_split

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff"}


def collect_images(source_dir):
    """Retourne (liste de chemins, liste de labels) triés par chemin."""
    paths = []
    labels = []
    for class_dir in sorted(source_dir.iterdir()):
        if not class_dir.is_dir():
            continue
        for img in sorted(class_dir.iterdir()):
            if img.suffix.lower() in IMAGE_EXTENSIONS:
                paths.append(img)
                labels.append(class_dir.name)
    return paths, labels


def copy_files(file_paths, file_labels, dest_dir):
    """Copie les fichiers dans dest_dir/{label}/{filename}."""
    for path, label in zip(file_paths, file_labels):
        out_dir = dest_dir / label
        out_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, out_dir / path.name)


def write_manifest(
    output_dir,
    train_paths, train_labels,
    val_paths, val_labels,
    test_paths, test_labels,
):
    """Écrit le manifeste CSV et retourne son chemin."""
    manifest_path = output_dir / "manifest.csv"
    with open(manifest_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["filename", "class", "split", "source_path"])
        for split_name, paths, labels in [
            ("train", train_paths, train_labels),
            ("val", val_paths, val_labels),
            ("test", test_paths, test_labels),
        ]:
            for p, lbl in zip(paths, labels):
                writer.writerow([p.name, lbl, split_name, str(p)])
    return manifest_path


def write_report(
    output_dir,
    all_labels, train_labels, val_labels, test_labels,
    seed, train_ratio, val_ratio,
):
    """Écrit le rapport Markdown et retourne son chemin."""
    test_ratio = 1.0 - train_ratio - val_ratio
    classes = sorted(set(all_labels))
    total_counts = Counter(all_labels)
    train_counts = Counter(train_labels)
    val_counts = Counter(val_labels)
    test_counts = Counter(test_labels)

    report_path = output_dir / "split_report.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# Rapport de séparation des données\n\n")
        f.write(f"- **Date** : {datetime.now().isoformat()}\n")
        f.write(f"- **Seed** : {seed}\n")
        f.write(f"- **Proportions** : train={train_ratio:.0%}, ")
        f.write(f"val={val_ratio:.0%}, test={test_ratio:.0%}\n")
        f.write(f"- **Total images** : {len(all_labels)}\n")
        f.write(f"- **Classes** : {len(classes)}\n\n")

        f.write("## Répartition par classe\n\n")
        f.write("| Classe | Total | Train | Val | Test |\n")
        f.write("|--------|-------|-------|-----|------|\n")
        for cls in classes:
            f.write(
                f"| {cls} | {total_counts[cls]} | "
                f"{train_counts[cls]} | {val_counts[cls]} | "
                f"{test_counts[cls]} |\n"
            )
        f.write(
            f"| **Total** | **{len(all_labels)}** | "
            f"**{len(train_labels)}** | **{len(val_labels)}** | "
            f"**{len(test_labels)}** |\n"
        )

        f.write("\n## Déséquilibre de classes\n\n")
        max_cls = max(total_counts, key=total_counts.get)
        min_cls = min(total_counts, key=total_counts.get)
        f.write(f"- Classe la plus représentée : {max_cls} ({total_counts[max_cls]})\n")
        f.write(f"- Classe la moins représentée : {min_cls} ({total_counts[min_cls]})\n")
        f.write(f"- Ratio max/min : {total_counts[max_cls] / total_counts[min_cls]:.1f}:1\n")

    return report_path


def main():
    parser = argparse.ArgumentParser(
        description="Sépare les données PlantVillage en train/val/test.",
    )
    parser.add_argument(
        "--source-dir", type=str, required=True,
        help="Répertoire source (un sous-dossier par classe).",
    )
    parser.add_argument(
        "--output-dir", type=str,
        default="dev/data/plantvillage/splits",
        help="Répertoire de sortie.",
    )
    parser.add_argument(
        "--train-ratio", type=float, default=0.70,
        help="Proportion d'images pour l'entraînement (défaut : 0.70).",
    )
    parser.add_argument(
        "--val-ratio", type=float, default=0.15,
        help="Proportion d'images pour la validation (défaut : 0.15).",
    )
    parser.add_argument(
        "--seed", type=int, default=42,
        help="Graine aléatoire (défaut : 42).",
    )
    args = parser.parse_args()

    source_dir = Path(args.source_dir)
    output_dir = Path(args.output_dir)
    test_ratio = 1.0 - args.train_ratio - args.val_ratio

    if test_ratio <= 0:
        print("Erreur : train_ratio + val_ratio >= 1.0")
        sys.exit(1)
    if not source_dir.exists():
        print(f"Erreur : répertoire source introuvable : {source_dir}")
        sys.exit(1)

    # --- Collecte ---
    all_paths, all_labels = collect_images(source_dir)
    n_total = len(all_paths)
    n_classes = len(set(all_labels))

    if n_total == 0:
        print(f"Erreur : aucune image trouvée dans {source_dir}")
        sys.exit(1)

    print(f"Source      : {source_dir}")
    print(f"Classes     : {n_classes}")
    print(f"Images      : {n_total}")
    print(f"Proportions : train={args.train_ratio:.0%} / val={args.val_ratio:.0%} / test={test_ratio:.0%}")
    print(f"Seed        : {args.seed}")
    print()

    # --- Split en deux étapes ---
    # Étape 1 : train (70%) / reste (30%)
    rest_ratio = args.val_ratio + test_ratio
    train_paths, rest_paths, train_labels, rest_labels = train_test_split(
        all_paths, all_labels,
        test_size=rest_ratio,
        random_state=args.seed,
        stratify=all_labels,
    )

    # Étape 2 : val (50% du reste = 15%) / test (50% du reste = 15%)
    val_fraction = args.val_ratio / rest_ratio
    val_paths, test_paths, val_labels, test_labels = train_test_split(
        rest_paths, rest_labels,
        test_size=1.0 - val_fraction,
        random_state=args.seed,
        stratify=rest_labels,
    )

    print(f"Train : {len(train_paths)} images")
    print(f"Val   : {len(val_paths)} images")
    print(f"Test  : {len(test_paths)} images")
    print()

    # --- Copie physique ---
    print("Copie des fichiers...")
    for split_name, paths, labels in [
        ("train", train_paths, train_labels),
        ("val", val_paths, val_labels),
        ("test", test_paths, test_labels),
    ]:
        split_dir = output_dir / split_name
        if split_dir.exists():
            shutil.rmtree(split_dir)
        copy_files(paths, labels, split_dir)
        print(f"  {split_name}/ : {len(paths)} fichiers copiés")

    # --- Manifeste ---
    manifest_path = write_manifest(
        output_dir, train_paths, train_labels,
        val_paths, val_labels, test_paths, test_labels,
    )
    print(f"\nManifeste : {manifest_path}")

    # --- Rapport ---
    report_path = write_report(
        output_dir, all_labels, train_labels, val_labels, test_labels,
        args.seed, args.train_ratio, args.val_ratio,
    )
    print(f"Rapport   : {report_path}")
    print("\nTerminé.")


if __name__ == "__main__":
    main()
