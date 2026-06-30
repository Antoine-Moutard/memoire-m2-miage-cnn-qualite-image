# Évaluation : low_contrast_level_2

- **Date** : 2026-04-27T23:05:33.532235
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9560 |
| precision_macro | 0.9609 |
| recall_macro | 0.9459 |
| f1_macro | 0.9515 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.86      0.99      0.92       319
                        Tomato___Early_blight       0.99      0.88      0.93       150
                         Tomato___Late_blight       0.90      1.00      0.95       287
                           Tomato___Leaf_Mold       0.98      0.94      0.96       143
                  Tomato___Septoria_leaf_spot       1.00      0.96      0.98       266
Tomato___Spider_mites Two-spotted_spider_mite       0.92      0.97      0.94       252
                         Tomato___Target_Spot       1.00      0.88      0.94       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       1.00      0.95      0.97       804
                 Tomato___Tomato_mosaic_virus       1.00      0.89      0.94        56
                             Tomato___healthy       0.98      1.00      0.99       238

                                     accuracy                           0.96      2725
                                    macro avg       0.96      0.95      0.95      2725
                                 weighted avg       0.96      0.96      0.96      2725

```
