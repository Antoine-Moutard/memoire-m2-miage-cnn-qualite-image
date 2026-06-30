# Évaluation : motion_blur_level_2

- **Date** : 2026-03-18T22:57:55.998409
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9299 |
| precision_macro | 0.9324 |
| recall_macro | 0.9172 |
| f1_macro | 0.9104 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.95      0.89      0.92       319
                        Tomato___Early_blight       0.59      0.98      0.74       150
                         Tomato___Late_blight       0.95      1.00      0.97       287
                           Tomato___Leaf_Mold       0.95      0.99      0.97       143
                  Tomato___Septoria_leaf_spot       0.98      0.96      0.97       266
Tomato___Spider_mites Two-spotted_spider_mite       0.94      0.96      0.95       252
                         Tomato___Target_Spot       1.00      0.48      0.65       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.96      1.00      0.98       804
                 Tomato___Tomato_mosaic_virus       1.00      1.00      1.00        56
                             Tomato___healthy       1.00      0.90      0.95       238

                                     accuracy                           0.93      2725
                                    macro avg       0.93      0.92      0.91      2725
                                 weighted avg       0.95      0.93      0.93      2725

```
