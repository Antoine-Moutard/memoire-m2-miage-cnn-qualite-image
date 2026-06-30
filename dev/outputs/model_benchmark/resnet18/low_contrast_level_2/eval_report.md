# Évaluation : low_contrast_level_2

- **Date** : 2026-04-27T18:48:41.771659
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9240 |
| precision_macro | 0.9286 |
| recall_macro | 0.8804 |
| f1_macro | 0.8963 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.87      0.94      0.90       319
                        Tomato___Early_blight       0.91      0.71      0.79       150
                         Tomato___Late_blight       0.77      1.00      0.87       287
                           Tomato___Leaf_Mold       0.91      0.94      0.92       143
                  Tomato___Septoria_leaf_spot       1.00      0.84      0.91       266
Tomato___Spider_mites Two-spotted_spider_mite       0.93      0.98      0.96       252
                         Tomato___Target_Spot       0.97      0.68      0.80       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       1.00      0.73      0.85        56
                             Tomato___healthy       0.96      0.99      0.98       238

                                     accuracy                           0.92      2725
                                    macro avg       0.93      0.88      0.90      2725
                                 weighted avg       0.93      0.92      0.92      2725

```
