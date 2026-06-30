# Évaluation : low_brightness_level_1

- **Date** : 2026-03-18T22:59:23.783902
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9567 |
| precision_macro | 0.9536 |
| recall_macro | 0.9462 |
| f1_macro | 0.9478 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.91      0.95      0.93       319
                        Tomato___Early_blight       0.91      0.92      0.92       150
                         Tomato___Late_blight       0.90      1.00      0.95       287
                           Tomato___Leaf_Mold       0.91      0.99      0.95       143
                  Tomato___Septoria_leaf_spot       1.00      0.83      0.91       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      1.00      0.98       252
                         Tomato___Target_Spot       0.99      0.81      0.89       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.98      0.96      0.97        56
                             Tomato___healthy       0.98      1.00      0.99       238

                                     accuracy                           0.96      2725
                                    macro avg       0.95      0.95      0.95      2725
                                 weighted avg       0.96      0.96      0.96      2725

```
