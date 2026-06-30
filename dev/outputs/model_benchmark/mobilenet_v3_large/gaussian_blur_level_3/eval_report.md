# Évaluation : gaussian_blur_level_3

- **Date** : 2026-04-28T23:49:51.546822
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.4440 |
| precision_macro | 0.5867 |
| recall_macro | 0.3170 |
| f1_macro | 0.2792 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.00      0.00      0.00       319
                        Tomato___Early_blight       0.65      0.17      0.27       150
                         Tomato___Late_blight       1.00      0.03      0.07       287
                           Tomato___Leaf_Mold       0.37      0.80      0.50       143
                  Tomato___Septoria_leaf_spot       0.67      0.01      0.01       266
Tomato___Spider_mites Two-spotted_spider_mite       0.89      0.10      0.18       252
                         Tomato___Target_Spot       0.55      0.67      0.61       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.40      1.00      0.58       804
                 Tomato___Tomato_mosaic_virus       0.33      0.02      0.03        56
                             Tomato___healthy       1.00      0.37      0.54       238

                                     accuracy                           0.44      2725
                                    macro avg       0.59      0.32      0.28      2725
                                 weighted avg       0.56      0.44      0.33      2725

```
