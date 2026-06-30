# Évaluation : clean_test

- **Date** : 2026-04-28T23:49:13.435083
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9721 |
| precision_macro | 0.9600 |
| recall_macro | 0.9702 |
| f1_macro | 0.9641 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.95      0.97       319
                        Tomato___Early_blight       0.89      0.94      0.91       150
                         Tomato___Late_blight       0.99      0.92      0.96       287
                           Tomato___Leaf_Mold       0.90      1.00      0.95       143
                  Tomato___Septoria_leaf_spot       0.99      0.99      0.99       266
Tomato___Spider_mites Two-spotted_spider_mite       1.00      0.91      0.95       252
                         Tomato___Target_Spot       0.92      0.99      0.96       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.93      1.00      0.97        56
                             Tomato___healthy       0.99      1.00      1.00       238

                                     accuracy                           0.97      2725
                                    macro avg       0.96      0.97      0.96      2725
                                 weighted avg       0.97      0.97      0.97      2725

```
