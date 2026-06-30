# Évaluation : robust_clean_test

- **Date** : 2026-03-23T20:56:53.710188
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9787 |
| precision_macro | 0.9702 |
| recall_macro | 0.9721 |
| f1_macro | 0.9707 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.98      0.99      0.99       319
                        Tomato___Early_blight       0.95      0.90      0.92       150
                         Tomato___Late_blight       0.99      0.98      0.98       287
                           Tomato___Leaf_Mold       0.95      0.97      0.96       143
                  Tomato___Septoria_leaf_spot       0.96      0.99      0.97       266
Tomato___Spider_mites Two-spotted_spider_mite       0.94      1.00      0.97       252
                         Tomato___Target_Spot       0.99      0.90      0.95       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       1.00      0.99      1.00       804
                 Tomato___Tomato_mosaic_virus       0.95      1.00      0.97        56
                             Tomato___healthy       0.99      1.00      0.99       238

                                     accuracy                           0.98      2725
                                    macro avg       0.97      0.97      0.97      2725
                                 weighted avg       0.98      0.98      0.98      2725

```
