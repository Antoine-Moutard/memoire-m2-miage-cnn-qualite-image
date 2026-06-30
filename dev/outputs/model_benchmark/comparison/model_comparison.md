# Comparaison inter-architectures (benchmark vision)

- **Date** : 2026-05-04T13:21:30.870776
- **Racine** : `dev\outputs\model_benchmark`
- Tableau **partiel** : les lignes marquées `manquant` correspondent à des runs non encore exécutés sur cette machine.

## Synthèse

| Modèle | Famille | # params | Temps train (s) | Acc clean | F1 clean | F1 PlantDoc |
|---|---|---:|---:|---:|---:|---:|
| resnet18 | CNN résiduel | 11.18 M | 9976 | 0.9864 | 0.9842 | 0.1640 |
| efficientnet_b0 | CNN à scaling composé | 4.02 M | 13199 | 0.9960 | 0.9948 | 0.2125 |
| densenet121 | CNN à connectivité dense | 6.96 M | 37418 | 0.9905 | 0.9875 | 0.1645 |
| mobilenet_v3_large | CNN mobile-first | 4.21 M | 2172 | 0.9721 | 0.9641 | 0.2362 |
| swin_t | Vision Transformer hiérarchique | 27.53 M | 27440 | 0.3420 | 0.0964 | 0.0404 |

## F1 macro par condition

| Modèle | clean_test | low_brightness_level_3 | gaussian_blur_level_3 | downsample_upsample_level_3 | smartphone_low_light | messaging_recompression | low_contrast_level_2 | plantdoc |
|---| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| resnet18 | 0.9842 | 0.2556 | 0.4081 | 0.4870 | 0.2382 | 0.6443 | 0.8963 | 0.1640 |
| efficientnet_b0 | 0.9948 | 0.6428 | 0.2795 | 0.4240 | 0.4526 | 0.7123 | 0.9515 | 0.2125 |
| densenet121 | 0.9875 | 0.3092 | 0.2093 | 0.2880 | 0.1883 | 0.5880 | 0.8569 | 0.1645 |
| mobilenet_v3_large | 0.9641 | 0.6444 | 0.2792 | 0.4939 | 0.4837 | 0.6496 | 0.8990 | 0.2362 |
| swin_t | 0.0964 | 0.0191 | 0.0970 | 0.0972 | 0.0187 | 0.0981 | 0.1003 | 0.0404 |

## Lecture

- *clean_test* : test PlantVillage propre (in-distribution).
- *low_brightness_level_3*, *gaussian_blur_level_3*, *downsample_upsample_level_3*, *low_contrast_level_2* : altérations individuelles parmi les plus destructrices identifiées sur ResNet18.
- *smartphone_low_light*, *messaging_recompression* : profils composites simulant des cas d'usage réalistes.
- *plantdoc* : validation externe, mêmes 8 classes communes qu'avec ResNet18.
