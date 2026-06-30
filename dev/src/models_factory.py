"""Factory d'instanciation des cinq architectures du benchmark (ResNet18, EfficientNet-B0, DenseNet121, MobileNetV3-Large, Swin-T)."""

import torch.nn as nn
from torchvision import models, transforms

IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]

SUPPORTED_MODELS = (
    "resnet18",
    "efficientnet_b0",
    "densenet121",
    "mobilenet_v3_large",
    "swin_t",
)

MODEL_FAMILIES = {
    "resnet18": "CNN résiduel",
    "efficientnet_b0": "CNN à scaling composé",
    "densenet121": "CNN à connectivité dense",
    "mobilenet_v3_large": "CNN mobile-first",
    "swin_t": "Vision Transformer hiérarchique",
}


def get_family(model_name):
    return MODEL_FAMILIES.get(model_name, "inconnu")


def _check_model_name(name):
    if name not in SUPPORTED_MODELS:
        raise ValueError(
            f"Modèle inconnu : {name!r}. "
            f"Modèles supportés : {SUPPORTED_MODELS}.",
        )


def create_model(model_name, num_classes, pretrained=True):
    """Instancie un modèle torchvision et remplace sa tête de classification."""
    _check_model_name(model_name)

    if model_name == "resnet18":
        weights = models.ResNet18_Weights.IMAGENET1K_V1 if pretrained else None
        model = models.resnet18(weights=weights)
        model.fc = nn.Linear(model.fc.in_features, num_classes)
        return model

    if model_name == "efficientnet_b0":
        weights = (
            models.EfficientNet_B0_Weights.IMAGENET1K_V1 if pretrained else None
        )
        model = models.efficientnet_b0(weights=weights)
        in_features = model.classifier[-1].in_features
        model.classifier[-1] = nn.Linear(in_features, num_classes)
        return model

    if model_name == "densenet121":
        weights = models.DenseNet121_Weights.IMAGENET1K_V1 if pretrained else None
        model = models.densenet121(weights=weights)
        model.classifier = nn.Linear(model.classifier.in_features, num_classes)
        return model

    if model_name == "mobilenet_v3_large":
        weights = (
            models.MobileNet_V3_Large_Weights.IMAGENET1K_V1
            if pretrained else None
        )
        model = models.mobilenet_v3_large(weights=weights)
        in_features = model.classifier[-1].in_features
        model.classifier[-1] = nn.Linear(in_features, num_classes)
        return model

    if model_name == "swin_t":
        weights = models.Swin_T_Weights.IMAGENET1K_V1 if pretrained else None
        model = models.swin_t(weights=weights)
        model.head = nn.Linear(model.head.in_features, num_classes)
        return model

    raise AssertionError("Branche inatteignable.")


def count_parameters(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


def get_eval_transform(image_size):
    """Resize 256 → CenterCrop → ToTensor → normalisation ImageNet."""
    return transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(image_size),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
    ])


def get_baseline_train_transform(image_size):
    """Augmentation baseline : RandomCrop + flip horizontal."""
    return transforms.Compose([
        transforms.Resize(256),
        transforms.RandomCrop(image_size),
        transforms.RandomHorizontalFlip(),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
    ])
