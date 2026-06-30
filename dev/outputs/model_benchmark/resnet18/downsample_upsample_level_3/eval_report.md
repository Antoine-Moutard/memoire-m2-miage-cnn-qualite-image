# Évaluation : downsample_upsample_level_3

- **Date** : 2026-04-27T18:46:46.930228
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.6121 |
| precision_macro | 0.6795 |
| recall_macro | 0.5203 |
| f1_macro | 0.4870 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.94      0.58      0.72       319
                        Tomato___Early_blight       0.53      0.63      0.57       150
                         Tomato___Late_blight       0.41      0.98      0.58       287
                           Tomato___Leaf_Mold       0.52      0.89      0.66       143
                  Tomato___Septoria_leaf_spot       0.82      0.36      0.50       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      0.17      0.29       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.66      1.00      0.80       804
                 Tomato___Tomato_mosaic_virus       0.94      0.57      0.71        56
                             Tomato___healthy       1.00      0.02      0.04       238

                                     accuracy                           0.61      2725
                                    macro avg       0.68      0.52      0.49      2725
                                 weighted avg       0.68      0.61      0.54      2725

```
