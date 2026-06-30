# Évaluation : smartphone_low_light

- **Date** : 2026-04-28T19:04:42.965636
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.4209 |
| precision_macro | 0.5280 |
| recall_macro | 0.2426 |
| f1_macro | 0.1883 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.32      0.07      0.11       319
                        Tomato___Early_blight       0.47      0.31      0.37       150
                         Tomato___Late_blight       0.27      0.88      0.42       287
                           Tomato___Leaf_Mold       0.71      0.10      0.18       143
                  Tomato___Septoria_leaf_spot       0.00      0.00      0.00       266
Tomato___Spider_mites Two-spotted_spider_mite       1.00      0.02      0.05       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.50      1.00      0.67       804
                 Tomato___Tomato_mosaic_virus       1.00      0.04      0.07        56
                             Tomato___healthy       1.00      0.01      0.02       238

                                     accuracy                           0.42      2725
                                    macro avg       0.53      0.24      0.19      2725
                                 weighted avg       0.48      0.42      0.29      2725

```
