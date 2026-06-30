"""Boucle d'entraînement réutilisable partagée entre train_baseline.py et train_model.py."""

import json
import random
import time
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from PIL import Image
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from .models_factory import (
    IMAGENET_MEAN,
    IMAGENET_STD,
    create_model,
    get_baseline_train_transform,
    get_eval_transform,
)


class MildResolutionLoss:
    """Légère perte de résolution : downscale bilinéaire puis ré-agrandissement."""

    def __init__(self, scale=0.86, p=0.14):
        self.scale = scale
        self.p = p

    def __call__(self, img):
        if random.random() > self.p:
            return img
        w, h = img.size
        nw = max(2, int(w * self.scale))
        nh = max(2, int(h * self.scale))
        img = img.resize((nw, nh), Image.BILINEAR)
        return img.resize((w, h), Image.BILINEAR)


def build_train_transform(image_size, aug_config):
    """Construit le pipeline d'augmentation d'entraînement selon la config."""
    if not aug_config or aug_config.get("policy", "baseline") == "baseline":
        return get_baseline_train_transform(image_size)

    if aug_config["policy"] != "targeted_robust":
        raise ValueError(
            f"Policy d'augmentation inconnue : {aug_config.get('policy')}",
        )

    cj = aug_config.get("color_jitter", {})
    blur = aug_config.get("gaussian_blur", {})
    res = aug_config.get("mild_resolution", {})

    color_tf = transforms.ColorJitter(
        brightness=cj.get("brightness", 0.25),
        contrast=cj.get("contrast", 0.25),
        saturation=cj.get("saturation", 0.12),
        hue=cj.get("hue", 0.02),
    )
    color_p = float(cj.get("prob", 0.75))

    sigma = tuple(blur.get("sigma", [0.1, 1.0]))
    blur_tf = transforms.GaussianBlur(
        kernel_size=int(blur.get("kernel_size", 5)),
        sigma=sigma,
    )
    blur_p = float(blur.get("prob", 0.22))

    mild_res = MildResolutionLoss(
        scale=float(res.get("scale", 0.86)),
        p=float(res.get("prob", 0.14)),
    )

    normalize = transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    return transforms.Compose([
        transforms.Resize(256),
        transforms.RandomCrop(image_size),
        transforms.RandomHorizontalFlip(),
        mild_res,
        transforms.RandomApply([color_tf], p=color_p),
        transforms.RandomApply([blur_tf], p=blur_p),
        transforms.ToTensor(),
        normalize,
    ])


def get_transforms_from_config(config):
    image_size = config["data"]["image_size"]
    aug = config.get("training", {}).get("augmentation")
    train_tf = build_train_transform(image_size, aug)
    eval_tf = get_eval_transform(image_size)
    return train_tf, eval_tf


def run_epoch(model, loader, criterion, optimizer, device, train=True):
    """Une epoch d'entraînement ou d'évaluation. Retourne (loss, accuracy)."""
    if train:
        model.train()
    else:
        model.eval()

    running_loss = 0.0
    correct = 0
    total = 0

    ctx = torch.no_grad() if not train else torch.enable_grad()
    with ctx:
        for inputs, labels in loader:
            inputs, labels = inputs.to(device), labels.to(device)

            if train:
                optimizer.zero_grad()

            outputs = model(inputs)
            loss = criterion(outputs, labels)

            if train:
                loss.backward()
                optimizer.step()

            running_loss += loss.item() * inputs.size(0)
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()

    return running_loss / total, correct / total


def save_curves(history, output_dir):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    epochs = range(1, len(history["train_loss"]) + 1)

    ax1.plot(epochs, history["train_loss"], label="Train")
    ax1.plot(epochs, history["val_loss"], label="Val")
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Loss")
    ax1.set_title("Loss")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.plot(epochs, history["train_acc"], label="Train")
    ax2.plot(epochs, history["val_acc"], label="Val")
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Accuracy")
    ax2.set_title("Accuracy")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / "training_curves.png", dpi=150)
    plt.close()


def seed_everything(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def train_from_config(config, seed=None):
    """Entraîne un modèle à partir d'une config YAML déjà chargée."""
    if seed is not None:
        config["training"]["seed"] = seed
    seed_everything(config["training"]["seed"])

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device : {device}")

    image_size = config["data"]["image_size"]
    train_tf, eval_tf = get_transforms_from_config(config)

    splits_dir = Path(config["data"]["splits_dir"])
    train_ds = datasets.ImageFolder(splits_dir / "train", transform=train_tf)
    val_ds = datasets.ImageFolder(splits_dir / "val", transform=eval_tf)

    class_names = train_ds.classes
    num_classes = len(class_names)
    print(f"Classes ({num_classes}) : {class_names}")
    print(f"Train : {len(train_ds)} | Val : {len(val_ds)}")

    batch_size = config["training"]["batch_size"]
    train_loader = DataLoader(
        train_ds, batch_size=batch_size, shuffle=True, num_workers=0,
    )
    val_loader = DataLoader(
        val_ds, batch_size=batch_size, shuffle=False, num_workers=0,
    )

    model_name = config["model_name"]
    model = create_model(
        model_name=model_name,
        num_classes=num_classes,
        pretrained=config.get("pretrained", True),
    )
    model = model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(
        model.parameters(), lr=config["training"]["learning_rate"],
    )

    output_dir = Path(config["output"]["dir"])
    output_dir.mkdir(parents=True, exist_ok=True)

    aug = config.get("training", {}).get("augmentation")
    if aug is not None:
        with open(output_dir / "augmentation_policy.json", "w", encoding="utf-8") as f:
            json.dump(aug, f, indent=2, ensure_ascii=False)

    max_epochs = config["training"]["max_epochs"]
    patience = config["training"]["early_stopping"]["patience"]
    min_delta = config["training"]["early_stopping"]["min_delta"]

    history = {
        "train_loss": [], "train_acc": [],
        "val_loss": [], "val_acc": [],
    }
    best_val_loss = float("inf")
    epochs_no_improve = 0
    best_epoch = 0
    total_start = time.time()

    print(f"\nEntraînement — max {max_epochs} epochs, patience {patience}\n")

    for epoch in range(1, max_epochs + 1):
        t0 = time.time()

        train_loss, train_acc = run_epoch(
            model, train_loader, criterion, optimizer, device, train=True,
        )
        val_loss, val_acc = run_epoch(
            model, val_loader, criterion, None, device, train=False,
        )

        elapsed = time.time() - t0
        history["train_loss"].append(train_loss)
        history["train_acc"].append(train_acc)
        history["val_loss"].append(val_loss)
        history["val_acc"].append(val_acc)

        print(
            f"Epoch {epoch:2d}/{max_epochs} ({elapsed:.0f}s) — "
            f"train_loss={train_loss:.4f} train_acc={train_acc:.4f} | "
            f"val_loss={val_loss:.4f} val_acc={val_acc:.4f}"
        )

        if val_loss < best_val_loss - min_delta:
            best_val_loss = val_loss
            best_epoch = epoch
            epochs_no_improve = 0
            torch.save(model.state_dict(), output_dir / "best_model.pth")
        else:
            epochs_no_improve += 1
            if epochs_no_improve >= patience:
                print(
                    f"\nEarly stopping à l'epoch {epoch}. "
                    f"Meilleur epoch : {best_epoch} "
                    f"(val_loss={best_val_loss:.4f})"
                )
                break

    total_time = time.time() - total_start
    actual_epochs = len(history["train_loss"])

    # recharge le meilleur checkpoint avant de retourner
    model.load_state_dict(
        torch.load(output_dir / "best_model.pth", weights_only=True),
    )
    print(f"\nModèle rechargé depuis l'epoch {best_epoch}.")
    print(f"Temps total : {total_time:.0f}s ({total_time / 60:.1f} min)")

    save_curves(history, output_dir)

    with open(output_dir / "training_history.json", "w") as f:
        json.dump(history, f, indent=2)

    summary = {
        "timestamp": datetime.now().isoformat(),
        "experiment_name": config["experiment_name"],
        "model_name": model_name,
        "model_source": config.get("model_source", "torchvision"),
        "pretrained": config.get("pretrained", True),
        "device": str(device),
        "num_classes": num_classes,
        "class_names": class_names,
        "train_size": len(train_ds),
        "val_size": len(val_ds),
        "hyperparameters": {
            "batch_size": batch_size,
            "learning_rate": config["training"]["learning_rate"],
            "max_epochs": max_epochs,
            "actual_epochs": actual_epochs,
            "best_epoch": best_epoch,
            "patience": patience,
            "min_delta": min_delta,
            "seed": config["training"]["seed"],
            "image_size": image_size,
            "optimizer": "Adam",
            "criterion": "CrossEntropyLoss",
            "augmentation": aug,
        },
        "best_val_loss": best_val_loss,
        "best_val_acc": history["val_acc"][best_epoch - 1] if best_epoch else None,
        "final_train_acc": history["train_acc"][-1] if history["train_acc"] else None,
        "total_time_seconds": round(total_time, 1),
    }

    with open(output_dir / "training_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print(f"\nSorties sauvegardées dans {output_dir}/")
    print("  best_model.pth")
    print("  training_history.json")
    print("  training_summary.json")
    print("  training_curves.png")

    return summary
