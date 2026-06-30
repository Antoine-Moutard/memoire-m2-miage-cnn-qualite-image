# Évaluation : low_contrast_level_2

- **Date** : 2026-04-28T23:51:07.148595
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9167 |
| precision_macro | 0.9046 |
| recall_macro | 0.9122 |
| f1_macro | 0.8990 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.99      0.93      0.96       319
                        Tomato___Early_blight       0.80      0.89      0.84       150
                         Tomato___Late_blight       0.98      0.90      0.94       287
                           Tomato___Leaf_Mold       0.60      1.00      0.75       143
                  Tomato___Septoria_leaf_spot       0.99      0.84      0.91       266
Tomato___Spider_mites Two-spotted_spider_mite       0.99      0.78      0.87       252
                         Tomato___Target_Spot       0.74      0.98      0.84       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.99      0.94      0.96       804
                 Tomato___Tomato_mosaic_virus       0.98      0.88      0.92        56
                             Tomato___healthy       0.99      0.99      0.99       238

                                     accuracy                           0.92      2725
                                    macro avg       0.90      0.91      0.90      2725
                                 weighted avg       0.94      0.92      0.92      2725

```
