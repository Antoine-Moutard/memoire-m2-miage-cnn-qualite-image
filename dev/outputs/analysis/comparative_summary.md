# Synthese comparative globale

Date : 2026-03-23T17:49:36.674428

## Performance globale

| Condition | Accuracy | F1 macro | Delta Acc | Delta F1 |
|-----------|----------|----------|-----------|----------|
| **clean_test** | **0.9864** | **0.9842** | - | - |
| gaussian_blur_level_1 | 0.8628 | 0.8266 | -0.1237 | -0.1576 |
| gaussian_blur_level_2 | 0.6488 | 0.5435 | -0.3376 | -0.4407 |
| gaussian_blur_level_3 | 0.5626 | 0.4081 | -0.4239 | -0.5762 |
| defocus_blur_level_1 | 0.9416 | 0.9281 | -0.0448 | -0.0562 |
| defocus_blur_level_2 | 0.7827 | 0.7222 | -0.2037 | -0.2621 |
| defocus_blur_level_3 | 0.6895 | 0.5957 | -0.2969 | -0.3885 |
| motion_blur_level_1 | 0.9655 | 0.9575 | -0.0209 | -0.0267 |
| motion_blur_level_2 | 0.9299 | 0.9104 | -0.0565 | -0.0738 |
| motion_blur_level_3 | 0.8807 | 0.8464 | -0.1057 | -0.1378 |
| low_brightness_level_1 | 0.9567 | 0.9478 | -0.0297 | -0.0364 |
| low_brightness_level_2 | 0.8095 | 0.7158 | -0.1769 | -0.2685 |
| low_brightness_level_3 | 0.3985 | 0.2556 | -0.5879 | -0.7286 |
| high_brightness_level_1 | 0.9582 | 0.9472 | -0.0283 | -0.0371 |
| high_brightness_level_2 | 0.8253 | 0.7891 | -0.1611 | -0.1952 |
| high_brightness_level_3 | 0.6521 | 0.5856 | -0.3343 | -0.3987 |
| low_contrast_level_1 | 0.9791 | 0.9746 | -0.0073 | -0.0096 |
| low_contrast_level_2 | 0.9240 | 0.8963 | -0.0624 | -0.0880 |
| low_contrast_level_3 | 0.7262 | 0.5808 | -0.2602 | -0.4035 |
| gaussian_noise_level_1 | 0.9842 | 0.9818 | -0.0022 | -0.0025 |
| gaussian_noise_level_2 | 0.9824 | 0.9786 | -0.0040 | -0.0056 |
| gaussian_noise_level_3 | 0.9728 | 0.9636 | -0.0136 | -0.0206 |
| jpeg_compression_level_1 | 0.9824 | 0.9790 | -0.0040 | -0.0052 |
| jpeg_compression_level_2 | 0.9861 | 0.9832 | -0.0004 | -0.0010 |
| jpeg_compression_level_3 | 0.9703 | 0.9631 | -0.0161 | -0.0211 |
| jpeg_compression_level_4 | 0.9758 | 0.9702 | -0.0106 | -0.0140 |
| downsample_upsample_level_1 | 0.9204 | 0.9018 | -0.0660 | -0.0825 |
| downsample_upsample_level_2 | 0.7894 | 0.7312 | -0.1971 | -0.2530 |
| downsample_upsample_level_3 | 0.6121 | 0.4870 | -0.3743 | -0.4973 |
| smartphone_low_light | 0.4444 | 0.2382 | -0.5420 | -0.7460 |
| handheld_motion | 0.9284 | 0.9086 | -0.0580 | -0.0756 |
| messaging_recompression | 0.7273 | 0.6443 | -0.2591 | -0.3400 |
| **PlantDoc** | **0.2742** | **0.1640** | **-0.7122** | **-0.8202** |

## Degradations les plus destructrices

| Rang | Condition | F1 macro | Delta |
|------|-----------|----------|-------|
| 1 | smartphone_low_light | 0.2382 | -0.7460 |
| 2 | low_brightness_level_3 | 0.2556 | -0.7286 |
| 3 | gaussian_blur_level_3 | 0.4081 | -0.5762 |
| 4 | downsample_upsample_level_3 | 0.4870 | -0.4973 |
| 5 | gaussian_blur_level_2 | 0.5435 | -0.4407 |
| 6 | low_contrast_level_3 | 0.5808 | -0.4035 |
| 7 | high_brightness_level_3 | 0.5856 | -0.3987 |
| 8 | defocus_blur_level_3 | 0.5957 | -0.3885 |
| 9 | messaging_recompression | 0.6443 | -0.3400 |
| 10 | low_brightness_level_2 | 0.7158 | -0.2685 |
| - | **PlantDoc** | **0.1640** | **-0.8202** |

## Classes les plus fragiles (moyenne sur degradations)

| Classe | F1 propre | Chute moy. | Chute max |
|--------|-----------|------------|----------|
| Target sp. | 0.9757 | +0.4419 | +0.9757 |
| Healthy | 1.0000 | +0.2785 | +1.0000 |
| Early bl. | 0.9495 | +0.2515 | +0.7441 |
| Septoria | 0.9925 | +0.2168 | +0.9925 |
| Spider m. | 0.9901 | +0.1896 | +0.9158 |
| Bact. spot | 0.9760 | +0.1648 | +0.8041 |
| Mosaic v. | 0.9911 | +0.1643 | +0.9911 |
| Late bl. | 0.9812 | +0.1526 | +0.6623 |
| Leaf mold | 0.9930 | +0.1416 | +0.5839 |
| YLCV | 0.9932 | +0.0465 | +0.2257 |

## Proximite avec PlantDoc

| Rang | Condition | Acc | F1 | Distance |
|------|-----------|-----|-----|----------|
| 1 | low_brightness_level_3 | 0.3985 | 0.2556 | 0.1080 |
| 2 | smartphone_low_light | 0.4444 | 0.2382 | 0.1222 |
| 3 | gaussian_blur_level_3 | 0.5626 | 0.4081 | 0.2662 |
| 4 | downsample_upsample_level_3 | 0.6121 | 0.4870 | 0.3304 |
| 5 | gaussian_blur_level_2 | 0.6488 | 0.5435 | 0.3770 |
| 6 | high_brightness_level_3 | 0.6521 | 0.5856 | 0.3997 |
| 7 | defocus_blur_level_3 | 0.6895 | 0.5957 | 0.4235 |
| 8 | low_contrast_level_3 | 0.7262 | 0.5808 | 0.4344 |
| 9 | messaging_recompression | 0.7273 | 0.6443 | 0.4667 |
| 10 | defocus_blur_level_2 | 0.7827 | 0.7222 | 0.5333 |

## PlantDoc — performance par classe

| Classe | Precision | Recall | F1 | Support |
|--------|-----------|--------|-----|----------|
| Bact. spot | 0.3636 | 0.0364 | 0.0661 | 110.0 |
| Early bl. | 0.1720 | 0.3636 | 0.2336 | 88.0 |
| Late bl. | 0.3216 | 0.7387 | 0.4481 | 111.0 |
| Leaf mold | 0.3333 | 0.0769 | 0.1250 | 91.0 |
| Septoria | 0.2901 | 0.5033 | 0.3680 | 151.0 |
| YLCV | 0.3750 | 0.0395 | 0.0714 | 76.0 |
| Mosaic v. | 0.0000 | 0.0000 | 0.0000 | 54.0 |
| Healthy | 0.0000 | 0.0000 | 0.0000 | 63.0 |

## Principales confusions PlantDoc

Les lignes representent les classes reelles, les colonnes les predictions.

Confusions majeures (> 10% du support de la classe reelle) :

- Bact. spot -> Early bl. : 27/110 (25%)
- Bact. spot -> Late bl. : 25/110 (23%)
- Bact. spot -> Septoria : 50/110 (45%)
- Early bl. -> Late bl. : 24/88 (27%)
- Early bl. -> Septoria : 29/88 (33%)
- Late bl. -> Septoria : 15/111 (14%)
- Leaf mold -> Early bl. : 15/91 (16%)
- Leaf mold -> Late bl. : 56/91 (62%)
- Leaf mold -> Septoria : 11/91 (12%)
- Septoria -> Early bl. : 51/150 (34%)
- Septoria -> Late bl. : 17/150 (11%)
- YLCV -> Early bl. : 26/76 (34%)
- YLCV -> Late bl. : 8/76 (11%)
- YLCV -> Septoria : 38/76 (50%)
- Mosaic v. -> Early bl. : 16/54 (30%)
- Mosaic v. -> Late bl. : 23/54 (43%)
- Mosaic v. -> Septoria : 9/54 (17%)
- Healthy -> Early bl. : 8/63 (13%)
- Healthy -> Late bl. : 20/63 (32%)
- Healthy -> Septoria : 34/63 (54%)
