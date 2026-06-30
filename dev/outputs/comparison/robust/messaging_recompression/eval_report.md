# Évaluation : robust_messaging_recompression

- **Date** : 2026-03-23T20:59:46.961848
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9431 |
| precision_macro | 0.9321 |
| recall_macro | 0.9309 |
| f1_macro | 0.9279 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.92      0.94       319
                        Tomato___Early_blight       0.93      0.83      0.87       150
                         Tomato___Late_blight       0.95      0.94      0.94       287
                           Tomato___Leaf_Mold       0.73      0.99      0.84       143
                  Tomato___Septoria_leaf_spot       0.93      0.88      0.90       266
Tomato___Spider_mites Two-spotted_spider_mite       0.91      0.99      0.95       252
                         Tomato___Target_Spot       0.98      0.79      0.88       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.96      0.98      0.97        56
                             Tomato___healthy       0.99      1.00      0.99       238

                                     accuracy                           0.94      2725
                                    macro avg       0.93      0.93      0.93      2725
                                 weighted avg       0.95      0.94      0.94      2725

```
