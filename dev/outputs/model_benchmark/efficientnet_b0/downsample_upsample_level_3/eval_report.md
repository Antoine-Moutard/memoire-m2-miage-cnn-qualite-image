# Évaluation : downsample_upsample_level_3

- **Date** : 2026-04-27T23:04:08.386631
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5127 |
| precision_macro | 0.7666 |
| recall_macro | 0.4508 |
| f1_macro | 0.4240 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.02      0.04       319
                        Tomato___Early_blight       0.42      0.13      0.20       150
                         Tomato___Late_blight       0.20      0.96      0.33       287
                           Tomato___Leaf_Mold       0.98      0.37      0.54       143
                  Tomato___Septoria_leaf_spot       0.74      0.78      0.76       266
Tomato___Spider_mites Two-spotted_spider_mite       0.86      0.10      0.17       252
                         Tomato___Target_Spot       1.00      0.17      0.29       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.87      0.84      0.86       804
                 Tomato___Tomato_mosaic_virus       0.60      0.95      0.73        56
                             Tomato___healthy       1.00      0.19      0.32       238

                                     accuracy                           0.51      2725
                                    macro avg       0.77      0.45      0.42      2725
                                 weighted avg       0.80      0.51      0.49      2725

```
