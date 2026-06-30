"""Évaluation générique d'un modèle de classification : métriques, rapport Markdown, matrice de confusion."""

import csv
import json
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import torch
import torch.nn as nn
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from torch.utils.data import DataLoader
from torchvision import datasets

from .models_factory import create_model, get_eval_transform


def load_model(model_name, model_path, num_classes, device):
    """Charge un modèle depuis ses poids et le met en mode eval()."""
    model = create_model(model_name=model_name, num_classes=num_classes, pretrained=False)
    model.load_state_dict(
        torch.load(model_path, map_location=device, weights_only=True),
    )
    model = model.to(device)
    model.eval()
    return model


def predict(model, loader, device):
    all_preds = []
    all_labels = []

    with torch.no_grad():
        for inputs, labels in loader:
            inputs = inputs.to(device)
            outputs = model(inputs)
            _, preds = outputs.max(1)
            all_preds.extend(preds.cpu().numpy())
            all_labels.extend(labels.numpy())

    return np.array(all_labels), np.array(all_preds)


def save_confusion_matrix(y_true, y_pred, class_names, output_dir):
    cm = confusion_matrix(y_true, y_pred)

    # noms courts pour l'affichage (supprime le préfixe Tomato___)
    short_names = [
        c.replace("Tomato___", "").replace("_", " ") for c in class_names
    ]

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues",
        xticklabels=short_names, yticklabels=short_names,
        ax=ax,
    )
    ax.set_xlabel("Prédiction")
    ax.set_ylabel("Vérité")
    ax.set_title("Matrice de confusion")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output_dir / "confusion_matrix.png", dpi=150)
    plt.close()

    with open(output_dir / "confusion_matrix.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([""] + class_names)
        for i, row in enumerate(cm):
            writer.writerow([class_names[i]] + row.tolist())


def evaluate_and_save(
    model_path,
    test_dir,
    output_dir,
    num_classes,
    image_size,
    dataset_label="",
    model_name="resnet18",
):
    """Évalue un modèle sur un ImageFolder et sauvegarde les résultats."""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    model = load_model(model_name, model_path, num_classes, device)

    transform = get_eval_transform(image_size)
    test_ds = datasets.ImageFolder(test_dir, transform=transform)
    class_names = test_ds.classes

    loader = DataLoader(test_ds, batch_size=32, shuffle=False, num_workers=0)

    y_true, y_pred = predict(model, loader, device)

    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, average="macro", zero_division=0)
    rec = recall_score(y_true, y_pred, average="macro", zero_division=0)
    f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)

    cls_report = classification_report(
        y_true, y_pred, target_names=class_names, output_dict=True, zero_division=0,
    )
    cls_report_text = classification_report(
        y_true, y_pred, target_names=class_names, zero_division=0,
    )

    save_confusion_matrix(y_true, y_pred, class_names, output_path)

    metrics = {
        "accuracy": round(acc, 5),
        "precision_macro": round(prec, 5),
        "recall_macro": round(rec, 5),
        "f1_macro": round(f1, 5),
    }

    result = {
        "timestamp": datetime.now().isoformat(),
        "dataset_label": dataset_label or Path(test_dir).name,
        "test_dir": str(test_dir),
        "model_path": str(model_path),
        "model_name": model_name,
        "num_images": len(test_ds),
        "num_classes": num_classes,
        "device": str(device),
        "metrics": metrics,
        "per_class": {
            name: {
                "precision": round(cls_report[name]["precision"], 5),
                "recall": round(cls_report[name]["recall"], 5),
                "f1-score": round(cls_report[name]["f1-score"], 5),
                "support": cls_report[name]["support"],
            }
            for name in class_names
        },
    }

    with open(output_path / "eval_results.json", "w") as f:
        json.dump(result, f, indent=2)

    with open(output_path / "eval_report.md", "w", encoding="utf-8") as f:
        label = dataset_label or Path(test_dir).name
        f.write(f"# Évaluation : {label}\n\n")
        f.write(f"- **Date** : {result['timestamp']}\n")
        f.write(f"- **Modèle** : {model_name}\n")
        f.write(f"- **Poids** : {model_path}\n")
        f.write(f"- **Images** : {len(test_ds)}\n\n")
        f.write("## Métriques globales\n\n")
        f.write("| Métrique | Valeur |\n")
        f.write("|----------|--------|\n")
        for k, v in metrics.items():
            f.write(f"| {k} | {v:.4f} |\n")
        f.write(f"\n## Classification report\n\n```\n{cls_report_text}\n```\n")

    return metrics
