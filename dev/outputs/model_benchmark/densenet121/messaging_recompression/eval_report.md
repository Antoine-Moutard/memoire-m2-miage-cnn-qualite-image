# Évaluation : messaging_recompression

- **Date** : 2026-04-28T19:06:01.435928
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.6481 |
| precision_macro | 0.8311 |
| recall_macro | 0.5866 |
| f1_macro | 0.5880 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.95      0.52      0.67       319
                        Tomato___Early_blight       0.46      0.72      0.56       150
                         Tomato___Late_blight       0.59      0.98      0.74       287
                           Tomato___Leaf_Mold       0.89      0.66      0.76       143
                  Tomato___Septoria_leaf_spot       0.99      0.64      0.78       266
Tomato___Spider_mites Two-spotted_spider_mite       0.94      0.12      0.22       252
                         Tomato___Target_Spot       0.93      0.13      0.23       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.57      1.00      0.72       804
                 Tomato___Tomato_mosaic_virus       0.98      0.96      0.97        56
                             Tomato___healthy       1.00      0.13      0.22       238

                                     accuracy                           0.65      2725
                                    macro avg       0.83      0.59      0.59      2725
                                 weighted avg       0.78      0.65      0.59      2725

```
