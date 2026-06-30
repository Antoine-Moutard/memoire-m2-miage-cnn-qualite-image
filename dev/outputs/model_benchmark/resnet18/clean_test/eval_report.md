# Évaluation : clean_test

- **Date** : 2026-04-27T18:44:55.763235
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9864 |
| precision_macro | 0.9854 |
| recall_macro | 0.9833 |
| f1_macro | 0.9842 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.96      0.98       319
                        Tomato___Early_blight       0.96      0.94      0.95       150
                         Tomato___Late_blight       0.96      1.00      0.98       287
                           Tomato___Leaf_Mold       0.99      0.99      0.99       143
                  Tomato___Septoria_leaf_spot       0.99      0.99      0.99       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      1.00      0.99       252
                         Tomato___Target_Spot       1.00      0.96      0.98       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.99      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.98      1.00      0.99        56
                             Tomato___healthy       1.00      1.00      1.00       238

                                     accuracy                           0.99      2725
                                    macro avg       0.99      0.98      0.98      2725
                                 weighted avg       0.99      0.99      0.99      2725

```
