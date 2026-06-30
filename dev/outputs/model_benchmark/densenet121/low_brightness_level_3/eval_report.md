# Évaluation : low_brightness_level_3

- **Date** : 2026-04-28T19:00:47.095148
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5299 |
| precision_macro | 0.4729 |
| recall_macro | 0.3520 |
| f1_macro | 0.3092 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.19      0.16      0.17       319
                        Tomato___Early_blight       0.45      0.20      0.28       150
                         Tomato___Late_blight       0.28      1.00      0.43       287
                           Tomato___Leaf_Mold       1.00      0.01      0.01       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       0.83      0.50      0.63       252
                         Tomato___Target_Spot       0.50      0.00      0.01       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.84      0.98      0.91       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       0.64      0.66      0.65       238

                                     accuracy                           0.53      2725
                                    macro avg       0.47      0.35      0.31      2725
                                 weighted avg       0.55      0.53      0.46      2725

```
