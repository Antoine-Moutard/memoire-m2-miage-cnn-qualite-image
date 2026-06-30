# Rapport de génération des tests dégradés

- **Date** : 2026-03-18T18:55:48.647093
- **Seed** : 42
- **Source** : `dev/data/plantvillage/splits/test`
- **Config** : `dev/config/degradations.yaml`
- **Qualité JPEG de sauvegarde** : 95
- **Classes** : 10
- **Images source** : 2725

## Variantes générées

| Famille | Dégradation | Niveau | Paramètre | Images |
|---------|-------------|--------|-----------|--------|
| optical_blur | gaussian_blur | 1 | 1 | 2725 |
| optical_blur | gaussian_blur | 2 | 2 | 2725 |
| optical_blur | gaussian_blur | 3 | 3 | 2725 |
| optical_blur | defocus_blur | 1 | 1 | 2725 |
| optical_blur | defocus_blur | 2 | 2 | 2725 |
| optical_blur | defocus_blur | 3 | 3 | 2725 |
| optical_blur | motion_blur | 1 | 3 | 2725 |
| optical_blur | motion_blur | 2 | 5 | 2725 |
| optical_blur | motion_blur | 3 | 7 | 2725 |
| exposure_and_light | low_brightness | 1 | 0.8 | 2725 |
| exposure_and_light | low_brightness | 2 | 0.6 | 2725 |
| exposure_and_light | low_brightness | 3 | 0.4 | 2725 |
| exposure_and_light | high_brightness | 1 | 1.2 | 2725 |
| exposure_and_light | high_brightness | 2 | 1.4 | 2725 |
| exposure_and_light | high_brightness | 3 | 1.6 | 2725 |
| exposure_and_light | low_contrast | 1 | 0.9 | 2725 |
| exposure_and_light | low_contrast | 2 | 0.7 | 2725 |
| exposure_and_light | low_contrast | 3 | 0.5 | 2725 |
| sensor_noise | gaussian_noise | 1 | 0.01 | 2725 |
| sensor_noise | gaussian_noise | 2 | 0.03 | 2725 |
| sensor_noise | gaussian_noise | 3 | 0.05 | 2725 |
| compression_and_resolution | jpeg_compression | 1 | 90 | 2725 |
| compression_and_resolution | jpeg_compression | 2 | 70 | 2725 |
| compression_and_resolution | jpeg_compression | 3 | 50 | 2725 |
| compression_and_resolution | jpeg_compression | 4 | 30 | 2725 |
| compression_and_resolution | downsample_upsample | 1 | 0.75 | 2725 |
| compression_and_resolution | downsample_upsample | 2 | 0.5 | 2725 |
| compression_and_resolution | downsample_upsample | 3 | 0.25 | 2725 |
| composite | smartphone_low_light | - | low_brightness=0.5, gaussian_noise=0.03, jpeg_quality=50, gaussian_blur=1 | 2725 |
| composite | handheld_motion | - | motion_blur=5, gaussian_noise=0.02, jpeg_quality=70 | 2725 |
| composite | messaging_recompression | - | downsample_ratio=0.5, jpeg_quality=30 | 2725 |

**Total : 84475 images générées en 31 variantes.**
