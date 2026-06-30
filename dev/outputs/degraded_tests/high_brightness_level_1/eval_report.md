# Évaluation : high_brightness_level_1

- **Date** : 2026-03-18T23:01:48.443028
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9582 |
| precision_macro | 0.9506 |
| recall_macro | 0.9500 |
| f1_macro | 0.9472 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.89      0.94       319
                        Tomato___Early_blight       0.76      0.93      0.83       150
                         Tomato___Late_blight       0.96      0.99      0.97       287
                           Tomato___Leaf_Mold       0.99      0.98      0.98       143
                  Tomato___Septoria_leaf_spot       0.89      1.00      0.94       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      0.96      0.97       252
                         Tomato___Target_Spot       0.99      0.76      0.86       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.99      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.97      1.00      0.98        56
                             Tomato___healthy       1.00      0.99      1.00       238

                                     accuracy                           0.96      2725
                                    macro avg       0.95      0.95      0.95      2725
                                 weighted avg       0.96      0.96      0.96      2725

```
