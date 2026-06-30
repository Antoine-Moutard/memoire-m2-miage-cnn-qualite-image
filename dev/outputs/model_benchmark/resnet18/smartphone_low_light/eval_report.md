# Évaluation : smartphone_low_light

- **Date** : 2026-04-27T18:47:25.382615
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.4444 |
| precision_macro | 0.3035 |
| recall_macro | 0.3277 |
| f1_macro | 0.2382 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.70      0.17      0.28       319
                        Tomato___Early_blight       0.18      0.54      0.27       150
                         Tomato___Late_blight       0.24      1.00      0.38       287
                           Tomato___Leaf_Mold       0.36      0.68      0.47       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       0.59      0.04      0.07       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.97      0.85      0.90       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       0.00      0.00      0.00       238

                                     accuracy                           0.44      2725
                                    macro avg       0.30      0.33      0.24      2725
                                 weighted avg       0.48      0.44      0.39      2725

```
