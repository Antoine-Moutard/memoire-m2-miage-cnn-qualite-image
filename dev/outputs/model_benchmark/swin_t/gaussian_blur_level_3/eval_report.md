# Évaluation : gaussian_blur_level_3

- **Date** : 2026-04-28T06:56:34.029074
- **Modèle** : swin_t
- **Poids** : dev\outputs\model_benchmark\swin\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.3339 |
| precision_macro | 0.1148 |
| recall_macro | 0.1572 |
| f1_macro | 0.0970 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.00      0.00      0.00       319
                        Tomato___Early_blight       0.00      0.00      0.00       150
                         Tomato___Late_blight       0.52      0.05      0.08       287
                           Tomato___Leaf_Mold       0.00      0.00      0.00       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       0.00      0.00      0.00       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.34      0.94      0.50       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       0.29      0.58      0.38       238

                                     accuracy                           0.33      2725
                                    macro avg       0.11      0.16      0.10      2725
                                 weighted avg       0.18      0.33      0.19      2725

```
