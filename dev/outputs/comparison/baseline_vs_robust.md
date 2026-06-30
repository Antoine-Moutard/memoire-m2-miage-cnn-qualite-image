# Comparaison baseline vs robust (augmentation ciblee)

- **Date** : 2026-03-23T21:01:05.550422
- **Baseline** : `dev\outputs\baseline_resnet18_tomato\best_model.pth`
- **Robuste** : `dev\outputs\resnet18_robust_augmented\best_model.pth`

| Modele | Condition | Acc | P macro | R macro | F1 macro | dAcc vs clean (ref) | dF1 vs clean (ref) | dAcc robust-base | dF1 robust-base |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline | clean_test | 0.9864 | 0.9854 | 0.9833 | 0.9842 | +0.0000 | +0.0000 | +0.0000 | +0.0000 |
| baseline | low_brightness_level_3 | 0.3985 | 0.4007 | 0.2910 | 0.2556 | -0.5879 | -0.7286 | +0.0000 | +0.0000 |
| baseline | gaussian_blur_level_3 | 0.5626 | 0.6658 | 0.4380 | 0.4081 | -0.4239 | -0.5762 | +0.0000 | +0.0000 |
| baseline | downsample_upsample_level_3 | 0.6121 | 0.6795 | 0.5203 | 0.4870 | -0.3743 | -0.4973 | +0.0000 | +0.0000 |
| baseline | smartphone_low_light | 0.4444 | 0.3035 | 0.3277 | 0.2382 | -0.5420 | -0.7460 | +0.0000 | +0.0000 |
| baseline | messaging_recompression | 0.7273 | 0.7942 | 0.6855 | 0.6443 | -0.2591 | -0.3400 | +0.0000 | +0.0000 |
| baseline | low_contrast_level_2 | 0.9240 | 0.9286 | 0.8804 | 0.8963 | -0.0624 | -0.0880 | +0.0000 | +0.0000 |
| robust | clean_test | 0.9787 | 0.9702 | 0.9721 | 0.9707 | -0.0077 | -0.0135 | -0.0077 | -0.0135 |
| robust | low_brightness_level_3 | 0.5846 | 0.5907 | 0.4499 | 0.4120 | -0.4018 | -0.5722 | +0.1861 | +0.1564 |
| robust | gaussian_blur_level_3 | 0.8044 | 0.8300 | 0.7826 | 0.7747 | -0.1820 | -0.2095 | +0.2418 | +0.3667 |
| robust | downsample_upsample_level_3 | 0.8730 | 0.8796 | 0.8588 | 0.8514 | -0.1134 | -0.1329 | +0.2609 | +0.3644 |
| robust | smartphone_low_light | 0.5927 | 0.6487 | 0.4510 | 0.4008 | -0.3938 | -0.5835 | +0.1483 | +0.1626 |
| robust | messaging_recompression | 0.9431 | 0.9321 | 0.9309 | 0.9279 | -0.0433 | -0.0563 | +0.2158 | +0.2837 |
| robust | low_contrast_level_2 | 0.9732 | 0.9642 | 0.9637 | 0.9633 | -0.0132 | -0.0209 | +0.0492 | +0.0671 |
| baseline | plantdoc | 0.2742 | 0.2320 | 0.2198 | 0.1640 | -0.7122 | -0.8202 | +0.0000 | +0.0000 |
| robust | plantdoc | 0.2527 | 0.2945 | 0.2263 | 0.1872 | -0.7337 | -0.7971 | -0.0215 | +0.0231 |
