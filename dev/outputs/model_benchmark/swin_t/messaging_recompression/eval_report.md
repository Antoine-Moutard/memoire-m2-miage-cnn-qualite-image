# Évaluation : messaging_recompression

- **Date** : 2026-04-28T07:00:56.823123
- **Modèle** : swin_t
- **Poids** : dev\outputs\model_benchmark\swin\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.3449 |
| precision_macro | 0.1253 |
| recall_macro | 0.1739 |
| f1_macro | 0.0981 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.00      0.00      0.00       319
                        Tomato___Early_blight       0.00      0.00      0.00       150
                         Tomato___Late_blight       0.62      0.03      0.07       287
                           Tomato___Leaf_Mold       0.00      0.00      0.00       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       0.00      0.00      0.00       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.38      0.93      0.54       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       0.25      0.78      0.38       238

                                     accuracy                           0.34      2725
                                    macro avg       0.13      0.17      0.10      2725
                                 weighted avg       0.20      0.34      0.20      2725

```
