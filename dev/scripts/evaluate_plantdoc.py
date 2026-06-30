"""Évalue le modèle sur PlantDoc filtré (8 classes communes avec PlantVillage).

Gère le décalage d'indices entre les 8 classes PlantDoc et les 10 classes
du modèle en remappant explicitement les labels avant le calcul des métriques.

Usage : python dev/scripts/evaluate_plantdoc.py --config dev/config/baseline.yaml
"""

import argparse
import csv
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import torch
import yaml
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models_factory import (
    IMAGENET_MEAN,
    IMAGENET_STD,
    SUPPORTED_MODELS,
    create_model,
)

MODEL_CLASSES = [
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

MODEL_CLASS_TO_IDX = {name: i for i, name in enumerate(MODEL_CLASSES)}

COMMON_CLASSES = [
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]


def main():
    parser = argparse.ArgumentParser(
        description="Évalue la baseline PlantVillage sur PlantDoc filtré.",
    )
    parser.add_argument(
        "--config", type=str, default="dev/config/baseline.yaml",
    )
    parser.add_argument(
        "--model-path", type=str, default="",
        help="Chemin vers best_model.pth (prioritaire sur config output dir).",
    )
    parser.add_argument(
        "--output-dir", type=str, default="",
        help="Repertoire des sorties (defaut: dev/outputs/plantdoc_eval).",
    )
    parser.add_argument(
        "--model-name", type=str, default="resnet18",
        choices=list(SUPPORTED_MODELS),
        help=(
            "Nom du modèle (factory) ; par défaut resnet18 pour préserver "
            "la rétrocompatibilité avec les pipelines historiques."
        ),
    )
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device : {device}")

    if args.model_path:
        model_path = str(Path(args.model_path))
    else:
        model_path = str(
            Path(config["output"]["dir"]) / "best_model.pth",
        )
    num_classes = config["data"]["num_classes"]
    image_size = config["data"]["image_size"]
    plantdoc_dir = config["external_validation"]["plantdoc_dir"]
    output_dir = Path(
        args.output_dir if args.output_dir else "dev/outputs/plantdoc_eval",
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    model = create_model(
        model_name=args.model_name,
        num_classes=num_classes,
        pretrained=False,
    )
    model.load_state_dict(
        torch.load(model_path, map_location=device, weights_only=True),
    )
    model = model.to(device)
    model.eval()

    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(image_size),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
    ])

    dataset = datasets.ImageFolder(
        plantdoc_dir, transform=transform, allow_empty=True,
    )
    imagefolder_classes = dataset.classes

    print(f"PlantDoc : {len(dataset)} images, {len(imagefolder_classes)} classes")
    print(f"Classes ImageFolder : {imagefolder_classes}")

    idx_remap = {}
    for if_idx, class_name in enumerate(imagefolder_classes):
        if class_name in MODEL_CLASS_TO_IDX:
            idx_remap[if_idx] = MODEL_CLASS_TO_IDX[class_name]
        else:
            print(f"  ATTENTION: classe '{class_name}' inconnue du modele")

    print(f"\nMapping d'indices (ImageFolder -> modele) :")
    for if_idx, model_idx in sorted(idx_remap.items()):
        print(f"  {if_idx} ({imagefolder_classes[if_idx]}) -> {model_idx} ({MODEL_CLASSES[model_idx]})")

    loader = DataLoader(dataset, batch_size=32, shuffle=False, num_workers=0)

    all_true_model_idx = []
    all_pred_model_idx = []

    with torch.no_grad():
        for inputs, labels in loader:
            inputs = inputs.to(device)
            outputs = model(inputs)
            _, preds = outputs.max(1)

            for lab in labels.numpy():
                all_true_model_idx.append(idx_remap[lab])
            for p in preds.cpu().numpy():
                all_pred_model_idx.append(int(p))

    y_true = np.array(all_true_model_idx)
    y_pred = np.array(all_pred_model_idx)

    common_indices = sorted([MODEL_CLASS_TO_IDX[c] for c in COMMON_CLASSES])
    common_names = [MODEL_CLASSES[i] for i in common_indices]

    absent_in_true = set(range(10)) - set(y_true)
    pred_into_absent = Counter()
    for i, p in enumerate(y_pred):
        if p not in [MODEL_CLASS_TO_IDX[c] for c in COMMON_CLASSES]:
            pred_into_absent[MODEL_CLASSES[p]] += 1

    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(
        y_true, y_pred, labels=common_indices, average="macro", zero_division=0,
    )
    rec = recall_score(
        y_true, y_pred, labels=common_indices, average="macro", zero_division=0,
    )
    f1 = f1_score(
        y_true, y_pred, labels=common_indices, average="macro", zero_division=0,
    )

    print(f"\n=== Metriques globales (8 classes communes) ===")
    print(f"Accuracy  : {acc:.4f}")
    print(f"Precision : {prec:.4f}")
    print(f"Recall    : {rec:.4f}")
    print(f"F1 macro  : {f1:.4f}")

    if pred_into_absent:
        print(f"\nPredictions vers classes absentes de PlantDoc :")
        for cls_name, count in pred_into_absent.most_common():
            print(f"  {cls_name}: {count} predictions ({count/len(y_pred)*100:.1f}%)")
    else:
        print("\nAucune prediction vers les classes absentes de PlantDoc.")

    cm = confusion_matrix(y_true, y_pred, labels=common_indices)
    short_names = [
        c.replace("Tomato___", "").replace("_", " ") for c in common_names
    ]

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues",
        xticklabels=short_names, yticklabels=short_names,
        ax=ax,
    )
    ax.set_xlabel("Prediction")
    ax.set_ylabel("Verite")
    ax.set_title("Matrice de confusion - PlantDoc (8 classes communes)")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output_dir / "confusion_matrix.png", dpi=150)
    plt.close()

    with open(output_dir / "confusion_matrix.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([""] + common_names)
        for i, row in enumerate(cm):
            writer.writerow([common_names[i]] + row.tolist())

    cls_report_dict = classification_report(
        y_true, y_pred, labels=common_indices,
        target_names=common_names, output_dict=True, zero_division=0,
    )
    cls_report_text = classification_report(
        y_true, y_pred, labels=common_indices,
        target_names=common_names, zero_division=0,
    )

    metrics = {
        "accuracy": round(acc, 5),
        "precision_macro": round(prec, 5),
        "recall_macro": round(rec, 5),
        "f1_macro": round(f1, 5),
    }

    preds_outside = sum(pred_into_absent.values())

    result = {
        "timestamp": datetime.now().isoformat(),
        "dataset_label": "plantdoc_filtered",
        "test_dir": str(plantdoc_dir),
        "model_path": str(model_path),
        "model_name": args.model_name,
        "num_images": len(dataset),
        "num_common_classes": len(COMMON_CLASSES),
        "num_model_classes": num_classes,
        "common_classes": COMMON_CLASSES,
        "excluded_from_eval": [
            c for c in MODEL_CLASSES if c not in COMMON_CLASSES
        ],
        "device": str(device),
        "index_mapping": {
            imagefolder_classes[k]: {"imagefolder_idx": k, "model_idx": v}
            for k, v in idx_remap.items()
        },
        "metrics": metrics,
        "predictions_into_absent_classes": dict(pred_into_absent),
        "pct_predictions_outside_common": round(
            preds_outside / len(y_pred) * 100, 2,
        ) if preds_outside > 0 else 0.0,
        "per_class": {
            name: {
                "precision": round(cls_report_dict[name]["precision"], 5),
                "recall": round(cls_report_dict[name]["recall"], 5),
                "f1-score": round(cls_report_dict[name]["f1-score"], 5),
                "support": cls_report_dict[name]["support"],
            }
            for name in common_names
        },
    }

    with open(output_dir / "eval_results.json", "w") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    with open(output_dir / "eval_report.md", "w", encoding="utf-8") as f:
        f.write("# Evaluation : PlantDoc (validation externe)\n\n")
        f.write(f"- **Date** : {result['timestamp']}\n")
        f.write(f"- **Images** : {len(dataset)}\n")
        f.write(f"- **Classes communes** : {len(COMMON_CLASSES)} / {num_classes}\n")
        f.write(f"- **Modele** : {model_path}\n")
        f.write(f"- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)\n")
        f.write(f"- **Reentrainement** : aucun\n\n")

        f.write("## Metriques globales\n\n")
        f.write("| Metrique | Valeur |\n")
        f.write("|----------|--------|\n")
        for k, v in metrics.items():
            f.write(f"| {k} | {v:.4f} |\n")

        if pred_into_absent:
            f.write("\n## Predictions vers classes absentes de PlantDoc\n\n")
            f.write("| Classe predite | Nombre | % |\n")
            f.write("|---------------|--------|---|\n")
            for cls_name, count in pred_into_absent.most_common():
                f.write(f"| {cls_name} | {count} | {count/len(y_pred)*100:.1f}% |\n")

        f.write(f"\n## Classification report\n\n```\n{cls_report_text}\n```\n")

        f.write("\n## Mapping des classes\n\n")
        f.write("| Classe PlantVillage | Indice modele | Present dans PlantDoc |\n")
        f.write("|--------------------|--------------|-----------------------|\n")
        model_idx_present = set(idx_remap.values())
        for i, name in enumerate(MODEL_CLASSES):
            present = "oui" if i in model_idx_present else "non"
            f.write(f"| {name} | {i} | {present} |\n")

    print(f"\nSorties sauvegardees dans {output_dir}/")
    print(f"  eval_results.json")
    print(f"  eval_report.md")
    print(f"  confusion_matrix.png")
    print(f"  confusion_matrix.csv")


if __name__ == "__main__":
    main()
