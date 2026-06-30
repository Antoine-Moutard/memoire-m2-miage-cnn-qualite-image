# Évaluation : low_brightness_level_3

- **Date** : 2026-04-28T23:49:32.900359
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7068 |
| precision_macro | 0.7824 |
| recall_macro | 0.6977 |
| f1_macro | 0.6444 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.02      0.03       319
                        Tomato___Early_blight       0.42      0.73      0.54       150
                         Tomato___Late_blight       0.95      0.72      0.82       287
                           Tomato___Leaf_Mold       0.73      0.89      0.80       143
                  Tomato___Septoria_leaf_spot       0.90      0.36      0.51       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      0.48      0.65       252
                         Tomato___Target_Spot       0.30      0.99      0.46       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.93      0.98      0.95       804
                 Tomato___Tomato_mosaic_virus       0.63      0.93      0.75        56
                             Tomato___healthy       1.00      0.88      0.93       238

                                     accuracy                           0.71      2725
                                    macro avg       0.78      0.70      0.64      2725
                                 weighted avg       0.85      0.71      0.69      2725

```
