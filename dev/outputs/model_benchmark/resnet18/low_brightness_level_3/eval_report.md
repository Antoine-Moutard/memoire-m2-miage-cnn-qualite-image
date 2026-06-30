# Évaluation : low_brightness_level_3

- **Date** : 2026-04-27T18:45:33.290350
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.3985 |
| precision_macro | 0.4007 |
| recall_macro | 0.2910 |
| f1_macro | 0.2556 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.53      0.22      0.31       319
                        Tomato___Early_blight       0.15      0.31      0.21       150
                         Tomato___Late_blight       0.19      1.00      0.32       287
                           Tomato___Leaf_Mold       0.45      0.38      0.41       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       0.69      0.25      0.37       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.99      0.68      0.81       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       1.00      0.07      0.13       238

                                     accuracy                           0.40      2725
                                    macro avg       0.40      0.29      0.26      2725
                                 weighted avg       0.56      0.40      0.39      2725

```
