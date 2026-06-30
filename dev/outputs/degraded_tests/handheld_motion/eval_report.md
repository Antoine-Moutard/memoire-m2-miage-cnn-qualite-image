# Évaluation : handheld_motion

- **Date** : 2026-03-18T23:15:47.128213
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9284 |
| precision_macro | 0.9285 |
| recall_macro | 0.9155 |
| f1_macro | 0.9086 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.97      0.89      0.93       319
                        Tomato___Early_blight       0.60      0.97      0.74       150
                         Tomato___Late_blight       0.96      0.99      0.97       287
                           Tomato___Leaf_Mold       0.90      0.99      0.95       143
                  Tomato___Septoria_leaf_spot       0.98      0.96      0.97       266
Tomato___Spider_mites Two-spotted_spider_mite       0.91      0.95      0.93       252
                         Tomato___Target_Spot       1.00      0.51      0.68       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.96      1.00      0.98       804
                 Tomato___Tomato_mosaic_virus       1.00      1.00      1.00        56
                             Tomato___healthy       1.00      0.88      0.94       238

                                     accuracy                           0.93      2725
                                    macro avg       0.93      0.92      0.91      2725
                                 weighted avg       0.94      0.93      0.93      2725

```
