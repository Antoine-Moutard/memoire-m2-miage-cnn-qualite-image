# Évaluation : messaging_recompression

- **Date** : 2026-04-28T23:50:47.571985
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7072 |
| precision_macro | 0.7849 |
| recall_macro | 0.7141 |
| f1_macro | 0.6496 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.00      0.01       319
                        Tomato___Early_blight       0.50      0.88      0.64       150
                         Tomato___Late_blight       1.00      0.47      0.64       287
                           Tomato___Leaf_Mold       0.32      0.99      0.48       143
                  Tomato___Septoria_leaf_spot       0.93      0.37      0.53       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.67      0.79       252
                         Tomato___Target_Spot       0.62      0.85      0.72       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.78      0.99      0.87       804
                 Tomato___Tomato_mosaic_virus       0.77      0.98      0.87        56
                             Tomato___healthy       0.97      0.94      0.95       238

                                     accuracy                           0.71      2725
                                    macro avg       0.78      0.71      0.65      2725
                                 weighted avg       0.83      0.71      0.67      2725

```
