# Évaluation : low_brightness_level_3

- **Date** : 2026-04-27T23:03:12.133658
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.6437 |
| precision_macro | 0.8414 |
| recall_macro | 0.6139 |
| f1_macro | 0.6428 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.70      0.50      0.58       319
                        Tomato___Early_blight       0.90      0.41      0.57       150
                         Tomato___Late_blight       0.27      1.00      0.42       287
                           Tomato___Leaf_Mold       1.00      0.18      0.31       143
                  Tomato___Septoria_leaf_spot       0.90      0.81      0.86       266
Tomato___Spider_mites Two-spotted_spider_mite       0.74      0.63      0.68       252
                         Tomato___Target_Spot       1.00      0.30      0.46       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       1.00      0.66      0.80       804
                 Tomato___Tomato_mosaic_virus       1.00      0.77      0.87        56
                             Tomato___healthy       0.91      0.87      0.89       238

                                     accuracy                           0.64      2725
                                    macro avg       0.84      0.61      0.64      2725
                                 weighted avg       0.84      0.64      0.67      2725

```
