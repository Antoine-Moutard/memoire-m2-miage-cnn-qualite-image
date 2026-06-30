# Évaluation : smartphone_low_light

- **Date** : 2026-04-27T23:04:36.641611
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5207 |
| precision_macro | 0.6738 |
| recall_macro | 0.5014 |
| f1_macro | 0.4526 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.13      0.23       319
                        Tomato___Early_blight       0.17      0.77      0.28       150
                         Tomato___Late_blight       0.28      0.92      0.43       287
                           Tomato___Leaf_Mold       0.98      0.33      0.49       143
                  Tomato___Septoria_leaf_spot       0.84      0.72      0.78       266
Tomato___Spider_mites Two-spotted_spider_mite       0.75      0.06      0.11       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       1.00      0.76      0.86       804
                 Tomato___Tomato_mosaic_virus       0.76      1.00      0.86        56
                             Tomato___healthy       0.96      0.32      0.48       238

                                     accuracy                           0.52      2725
                                    macro avg       0.67      0.50      0.45      2725
                                 weighted avg       0.75      0.52      0.51      2725

```
