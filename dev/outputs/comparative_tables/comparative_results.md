# Tableau comparatif — Baseline vs jeux dégradés

- **Date** : 2026-03-18T23:16:37.146948
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth
- **Baseline accuracy** : 0.9864
- **Baseline F1 macro** : 0.9842

| Dataset | Famille | Dégradation | Niveau | Paramètre | Accuracy | Prec. macro | Rec. macro | F1 macro | Δ Accuracy | Δ F1 macro |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean_test | - | - | - | - | 0.9864 | 0.9854 | 0.9833 | 0.9842 | +0.0000 | +0.0000 |
| gaussian_blur_level_1 | optical_blur | gaussian_blur | 1 | 1 | 0.8628 | 0.8853 | 0.8401 | 0.8266 | -0.1237 | -0.1576 |
| gaussian_blur_level_2 | optical_blur | gaussian_blur | 2 | 2 | 0.6488 | 0.7878 | 0.5766 | 0.5435 | -0.3376 | -0.4407 |
| gaussian_blur_level_3 | optical_blur | gaussian_blur | 3 | 3 | 0.5626 | 0.6658 | 0.4380 | 0.4081 | -0.4239 | -0.5762 |
| defocus_blur_level_1 | optical_blur | defocus_blur | 1 | 1 | 0.9416 | 0.9399 | 0.9323 | 0.9281 | -0.0448 | -0.0562 |
| defocus_blur_level_2 | optical_blur | defocus_blur | 2 | 2 | 0.7827 | 0.8454 | 0.7473 | 0.7222 | -0.2037 | -0.2621 |
| defocus_blur_level_3 | optical_blur | defocus_blur | 3 | 3 | 0.6895 | 0.8025 | 0.6375 | 0.5957 | -0.2969 | -0.3885 |
| motion_blur_level_1 | optical_blur | motion_blur | 1 | 3 | 0.9655 | 0.9622 | 0.9592 | 0.9575 | -0.0209 | -0.0267 |
| motion_blur_level_2 | optical_blur | motion_blur | 2 | 5 | 0.9299 | 0.9324 | 0.9172 | 0.9104 | -0.0565 | -0.0738 |
| motion_blur_level_3 | optical_blur | motion_blur | 3 | 7 | 0.8807 | 0.8991 | 0.8561 | 0.8464 | -0.1057 | -0.1378 |
| low_brightness_level_1 | exposure_and_light | low_brightness | 1 | 0.8 | 0.9567 | 0.9536 | 0.9462 | 0.9478 | -0.0297 | -0.0364 |
| low_brightness_level_2 | exposure_and_light | low_brightness | 2 | 0.6 | 0.8095 | 0.8315 | 0.7318 | 0.7158 | -0.1769 | -0.2685 |
| low_brightness_level_3 | exposure_and_light | low_brightness | 3 | 0.4 | 0.3985 | 0.4007 | 0.2910 | 0.2556 | -0.5879 | -0.7286 |
| high_brightness_level_1 | exposure_and_light | high_brightness | 1 | 1.2 | 0.9582 | 0.9506 | 0.9500 | 0.9472 | -0.0283 | -0.0371 |
| high_brightness_level_2 | exposure_and_light | high_brightness | 2 | 1.4 | 0.8253 | 0.8602 | 0.8006 | 0.7891 | -0.1611 | -0.1952 |
| high_brightness_level_3 | exposure_and_light | high_brightness | 3 | 1.6 | 0.6521 | 0.8237 | 0.6007 | 0.5856 | -0.3343 | -0.3987 |
| low_contrast_level_1 | exposure_and_light | low_contrast | 1 | 0.9 | 0.9791 | 0.9791 | 0.9713 | 0.9746 | -0.0073 | -0.0096 |
| low_contrast_level_2 | exposure_and_light | low_contrast | 2 | 0.7 | 0.9240 | 0.9286 | 0.8804 | 0.8963 | -0.0624 | -0.0880 |
| low_contrast_level_3 | exposure_and_light | low_contrast | 3 | 0.5 | 0.7262 | 0.7938 | 0.5933 | 0.5808 | -0.2602 | -0.4035 |
| gaussian_noise_level_1 | sensor_noise | gaussian_noise | 1 | 0.01 | 0.9842 | 0.9837 | 0.9804 | 0.9818 | -0.0022 | -0.0025 |
| gaussian_noise_level_2 | sensor_noise | gaussian_noise | 2 | 0.03 | 0.9824 | 0.9794 | 0.9785 | 0.9786 | -0.0040 | -0.0056 |
| gaussian_noise_level_3 | sensor_noise | gaussian_noise | 3 | 0.05 | 0.9728 | 0.9592 | 0.9701 | 0.9636 | -0.0136 | -0.0206 |
| jpeg_compression_level_1 | compression_and_resolution | jpeg_compression | 1 | 90 | 0.9824 | 0.9809 | 0.9777 | 0.9790 | -0.0040 | -0.0052 |
| jpeg_compression_level_2 | compression_and_resolution | jpeg_compression | 2 | 70 | 0.9861 | 0.9846 | 0.9822 | 0.9832 | -0.0004 | -0.0010 |
| jpeg_compression_level_3 | compression_and_resolution | jpeg_compression | 3 | 50 | 0.9703 | 0.9665 | 0.9615 | 0.9631 | -0.0161 | -0.0211 |
| jpeg_compression_level_4 | compression_and_resolution | jpeg_compression | 4 | 30 | 0.9758 | 0.9702 | 0.9720 | 0.9702 | -0.0106 | -0.0140 |
| downsample_upsample_level_1 | compression_and_resolution | downsample_upsample | 1 | 0.75 | 0.9204 | 0.9248 | 0.9077 | 0.9018 | -0.0660 | -0.0825 |
| downsample_upsample_level_2 | compression_and_resolution | downsample_upsample | 2 | 0.5 | 0.7894 | 0.8484 | 0.7540 | 0.7312 | -0.1971 | -0.2530 |
| downsample_upsample_level_3 | compression_and_resolution | downsample_upsample | 3 | 0.25 | 0.6121 | 0.6795 | 0.5203 | 0.4870 | -0.3743 | -0.4973 |
| smartphone_low_light | composite | smartphone_low_light | - | - | 0.4444 | 0.3035 | 0.3277 | 0.2382 | -0.5420 | -0.7460 |
| handheld_motion | composite | handheld_motion | - | - | 0.9284 | 0.9285 | 0.9155 | 0.9086 | -0.0580 | -0.0756 |
| messaging_recompression | composite | messaging_recompression | - | - | 0.7273 | 0.7942 | 0.6855 | 0.6443 | -0.2591 | -0.3400 |
