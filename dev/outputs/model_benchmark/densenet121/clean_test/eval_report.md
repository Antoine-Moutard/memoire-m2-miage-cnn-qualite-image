# Évaluation : clean_test

- **Date** : 2026-04-28T18:59:27.334170
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9905 |
| precision_macro | 0.9906 |
| recall_macro | 0.9849 |
| f1_macro | 0.9875 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.99      0.99      0.99       319
                        Tomato___Early_blight       1.00      0.90      0.95       150
                         Tomato___Late_blight       0.97      1.00      0.98       287
                           Tomato___Leaf_Mold       1.00      0.99      0.99       143
                  Tomato___Septoria_leaf_spot       0.99      1.00      0.99       266
Tomato___Spider_mites Two-spotted_spider_mite       0.99      1.00      0.99       252
                         Tomato___Target_Spot       1.00      0.98      0.99       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.99      1.00      1.00       804
                 Tomato___Tomato_mosaic_virus       0.98      1.00      0.99        56
                             Tomato___healthy       1.00      1.00      1.00       238

                                     accuracy                           0.99      2725
                                    macro avg       0.99      0.98      0.99      2725
                                 weighted avg       0.99      0.99      0.99      2725

```
