# Évaluation : low_brightness_level_3

- **Date** : 2026-04-28T06:55:06.495268
- **Modèle** : swin_t
- **Poids** : dev\outputs\model_benchmark\swin\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.1053 |
| precision_macro | 0.0105 |
| recall_macro | 0.1000 |
| f1_macro | 0.0191 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.00      0.00      0.00       319
                        Tomato___Early_blight       0.00      0.00      0.00       150
                         Tomato___Late_blight       0.11      1.00      0.19       287
                           Tomato___Leaf_Mold       0.00      0.00      0.00       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       0.00      0.00      0.00       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.00      0.00      0.00       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       0.00      0.00      0.00       238

                                     accuracy                           0.11      2725
                                    macro avg       0.01      0.10      0.02      2725
                                 weighted avg       0.01      0.11      0.02      2725

```
