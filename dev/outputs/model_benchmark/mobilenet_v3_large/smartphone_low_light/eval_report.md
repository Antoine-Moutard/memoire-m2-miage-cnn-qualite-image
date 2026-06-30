# Évaluation : smartphone_low_light

- **Date** : 2026-04-28T23:50:29.009423
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5706 |
| precision_macro | 0.7408 |
| recall_macro | 0.5440 |
| f1_macro | 0.4837 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.95      0.26      0.40       319
                        Tomato___Early_blight       0.21      0.86      0.34       150
                         Tomato___Late_blight       0.99      0.30      0.46       287
                           Tomato___Leaf_Mold       0.30      0.97      0.45       143
                  Tomato___Septoria_leaf_spot       1.00      0.09      0.17       266
Tomato___Spider_mites Two-spotted_spider_mite       1.00      0.25      0.40       252
                         Tomato___Target_Spot       0.65      0.61      0.63       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.77      0.98      0.86       804
                 Tomato___Tomato_mosaic_virus       0.55      0.82      0.66        56
                             Tomato___healthy       1.00      0.31      0.47       238

                                     accuracy                           0.57      2725
                                    macro avg       0.74      0.54      0.48      2725
                                 weighted avg       0.81      0.57      0.55      2725

```
