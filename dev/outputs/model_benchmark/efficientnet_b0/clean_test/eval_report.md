# Évaluation : clean_test

- **Date** : 2026-04-27T23:02:43.812288
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9960 |
| precision_macro | 0.9957 |
| recall_macro | 0.9938 |
| f1_macro | 0.9948 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.99      1.00      1.00       319
                        Tomato___Early_blight       0.99      0.97      0.98       150
                         Tomato___Late_blight       0.98      1.00      0.99       287
                           Tomato___Leaf_Mold       1.00      0.99      0.99       143
                  Tomato___Septoria_leaf_spot       1.00      1.00      1.00       266
Tomato___Spider_mites Two-spotted_spider_mite       1.00      1.00      1.00       252
                         Tomato___Target_Spot       1.00      0.99      0.99       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       1.00      1.00      1.00       804
                 Tomato___Tomato_mosaic_virus       1.00      1.00      1.00        56
                             Tomato___healthy       1.00      1.00      1.00       238

                                     accuracy                           1.00      2725
                                    macro avg       1.00      0.99      0.99      2725
                                 weighted avg       1.00      1.00      1.00      2725

```
