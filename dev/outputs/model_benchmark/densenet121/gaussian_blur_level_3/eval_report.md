# Évaluation : gaussian_blur_level_3

- **Date** : 2026-04-28T19:02:06.121995
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.3868 |
| precision_macro | 0.5653 |
| recall_macro | 0.2079 |
| f1_macro | 0.2093 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.80      0.06      0.12       319
                        Tomato___Early_blight       1.00      0.06      0.11       150
                         Tomato___Late_blight       0.71      0.43      0.53       287
                           Tomato___Leaf_Mold       1.00      0.31      0.48       143
                  Tomato___Septoria_leaf_spot       0.81      0.20      0.32       266
Tomato___Spider_mites Two-spotted_spider_mite       0.00      0.00      0.00       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.33      1.00      0.50       804
                 Tomato___Tomato_mosaic_virus       1.00      0.02      0.04        56
                             Tomato___healthy       0.00      0.00      0.00       238

                                     accuracy                           0.39      2725
                                    macro avg       0.57      0.21      0.21      2725
                                 weighted avg       0.47      0.39      0.28      2725

```
