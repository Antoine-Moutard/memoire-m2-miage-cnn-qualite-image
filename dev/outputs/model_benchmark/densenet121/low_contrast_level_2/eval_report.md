# Évaluation : low_contrast_level_2

- **Date** : 2026-04-28T19:07:20.236279
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9061 |
| precision_macro | 0.9272 |
| recall_macro | 0.8311 |
| f1_macro | 0.8569 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.71      0.96      0.81       319
                        Tomato___Early_blight       0.99      0.55      0.71       150
                         Tomato___Late_blight       0.89      0.99      0.94       287
                           Tomato___Leaf_Mold       0.98      0.83      0.90       143
                  Tomato___Septoria_leaf_spot       0.99      0.73      0.84       266
Tomato___Spider_mites Two-spotted_spider_mite       0.82      1.00      0.90       252
                         Tomato___Target_Spot       0.93      0.79      0.85       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       1.00      0.46      0.63        56
                             Tomato___healthy       0.98      1.00      0.99       238

                                     accuracy                           0.91      2725
                                    macro avg       0.93      0.83      0.86      2725
                                 weighted avg       0.92      0.91      0.90      2725

```
