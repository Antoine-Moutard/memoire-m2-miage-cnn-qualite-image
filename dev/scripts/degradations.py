"""Fonctions de dégradation d'images pour le protocole expérimental.

Chaque fonction accepte une image PIL (RGB) et retourne une image PIL (RGB).
Les niveaux correspondent aux valeurs définies dans dev/config/degradations.yaml.
"""

import io

import cv2
import numpy as np
from PIL import Image, ImageEnhance


# ---------------------------------------------------------------------------
# Famille 1 : Flou optique
# ---------------------------------------------------------------------------

def gaussian_blur(image: Image.Image, sigma: float) -> Image.Image:
    """Flou gaussien isotrope (sigma en pixels)."""
    arr = np.array(image)
    ksize = int(2 * np.ceil(3 * sigma) + 1)
    blurred = cv2.GaussianBlur(arr, (ksize, ksize), sigmaX=sigma, sigmaY=sigma)
    return Image.fromarray(blurred)


def defocus_blur(image: Image.Image, radius: int) -> Image.Image:
    """Flou de défocalisation par noyau disque (radius en pixels)."""
    arr = np.array(image)
    radius = int(radius)
    diameter = 2 * radius + 1
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (diameter, diameter))
    kernel = kernel.astype(np.float32) / kernel.sum()
    blurred = cv2.filter2D(arr, -1, kernel)
    return Image.fromarray(blurred)


def motion_blur(image: Image.Image, kernel_size: int) -> Image.Image:
    """Flou de mouvement horizontal (kernel_size en pixels)."""
    arr = np.array(image)
    kernel_size = int(kernel_size)
    kernel = np.zeros((kernel_size, kernel_size), dtype=np.float32)
    kernel[kernel_size // 2, :] = 1.0 / kernel_size
    blurred = cv2.filter2D(arr, -1, kernel)
    return Image.fromarray(blurred)


# ---------------------------------------------------------------------------
# Famille 2 : Exposition et lumière
# ---------------------------------------------------------------------------

def low_brightness(image: Image.Image, factor: float) -> Image.Image:
    """Réduction de luminosité (factor < 1)."""
    return ImageEnhance.Brightness(image).enhance(factor)


def high_brightness(image: Image.Image, factor: float) -> Image.Image:
    """Augmentation de luminosité (factor > 1)."""
    return ImageEnhance.Brightness(image).enhance(factor)


def low_contrast(image: Image.Image, factor: float) -> Image.Image:
    """Réduction de contraste (factor < 1)."""
    return ImageEnhance.Contrast(image).enhance(factor)


# ---------------------------------------------------------------------------
# Famille 3 : Bruit capteur
# ---------------------------------------------------------------------------

def gaussian_noise(
    image: Image.Image,
    sigma: float,
    rng=None,
) -> Image.Image:
    """Bruit gaussien additif (sigma dans l'espace [0, 1])."""
    if rng is None:
        rng = np.random.default_rng()
    arr = np.array(image).astype(np.float32) / 255.0
    noise = rng.normal(0.0, sigma, arr.shape).astype(np.float32)
    noisy = np.clip(arr + noise, 0.0, 1.0)
    return Image.fromarray((noisy * 255).astype(np.uint8))


# ---------------------------------------------------------------------------
# Famille 4 : Compression et résolution
# ---------------------------------------------------------------------------

def jpeg_compression(image: Image.Image, quality: int) -> Image.Image:
    """Compression JPEG avec artefacts de bloc (quality : 1–100)."""
    quality = int(quality)
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=quality)
    buffer.seek(0)
    compressed = Image.open(buffer).copy()
    buffer.close()
    return compressed


def downsample_upsample(image: Image.Image, ratio: float) -> Image.Image:
    """Perte de résolution par redimensionnement aller-retour (ratio < 1)."""
    w, h = image.size
    small_w = max(1, int(w * ratio))
    small_h = max(1, int(h * ratio))
    small = image.resize((small_w, small_h), Image.BILINEAR)
    return small.resize((w, h), Image.BILINEAR)


# ---------------------------------------------------------------------------
# Registre et fonctions utilitaires
# ---------------------------------------------------------------------------

DEGRADATION_REGISTRY = {
    "gaussian_blur":      {"fn": gaussian_blur,      "param": "sigma"},
    "defocus_blur":       {"fn": defocus_blur,       "param": "radius"},
    "motion_blur":        {"fn": motion_blur,        "param": "kernel_size"},
    "low_brightness":     {"fn": low_brightness,     "param": "factor"},
    "high_brightness":    {"fn": high_brightness,    "param": "factor"},
    "low_contrast":       {"fn": low_contrast,       "param": "factor"},
    "gaussian_noise":     {"fn": gaussian_noise,     "param": "sigma"},
    "jpeg_compression":   {"fn": jpeg_compression,   "param": "quality"},
    "downsample_upsample": {"fn": downsample_upsample, "param": "ratio"},
}

COMPOSITE_COMPONENT_MAP = {
    "low_brightness":  "low_brightness",
    "high_brightness": "high_brightness",
    "low_contrast":    "low_contrast",
    "gaussian_noise":  "gaussian_noise",
    "gaussian_blur":   "gaussian_blur",
    "motion_blur":     "motion_blur",
    "jpeg_quality":    "jpeg_compression",
    "downsample_ratio": "downsample_upsample",
}

_COMPOSITE_ORDER = [
    "gaussian_blur", "motion_blur",
    "low_brightness", "high_brightness", "low_contrast",
    "gaussian_noise",
    "downsample_ratio", "jpeg_quality",
]


def apply_degradation(
    image: Image.Image, name: str, level, *, rng=None,
) -> Image.Image:
    """Applique une dégradation nommée (clé du DEGRADATION_REGISTRY) à une image."""
    if name not in DEGRADATION_REGISTRY:
        raise ValueError(f"Dégradation inconnue : {name}")
    entry = DEGRADATION_REGISTRY[name]
    fn = entry["fn"]
    if name == "gaussian_noise":
        return fn(image, level, rng=rng)
    return fn(image, level)


def apply_composite(
    image: Image.Image, components: dict, *, rng=None,
) -> Image.Image:
    """Applique un profil composite (flou → photométrie → bruit → compression)."""
    result = image.copy()
    for key in _COMPOSITE_ORDER:
        if key not in components:
            continue
        value = components[key]
        deg_name = COMPOSITE_COMPONENT_MAP[key]
        result = apply_degradation(result, deg_name, value, rng=rng)
    return result
