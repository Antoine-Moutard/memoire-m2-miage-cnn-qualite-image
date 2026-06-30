# Évaluation : messaging_recompression

- **Date** : 2026-04-27T23:05:05.119474
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7545 |
| precision_macro | 0.8167 |
| recall_macro | 0.7340 |
| f1_macro | 0.7123 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.97      0.35      0.52       319
                        Tomato___Early_blight       0.37      0.79      0.50       150
                         Tomato___Late_blight       0.48      0.98      0.65       287
                           Tomato___Leaf_Mold       0.89      0.88      0.89       143
                  Tomato___Septoria_leaf_spot       0.78      0.91      0.84       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.68      0.80       252
                         Tomato___Target_Spot       0.96      0.54      0.69       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.93      0.97      0.95       804
                 Tomato___Tomato_mosaic_virus       0.82      1.00      0.90        56
                             Tomato___healthy       1.00      0.24      0.39       238

                                     accuracy                           0.75      2725
                                    macro avg       0.82      0.73      0.71      2725
                                 weighted avg       0.85      0.75      0.74      2725

```
