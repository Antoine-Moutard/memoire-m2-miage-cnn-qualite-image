# Évaluation : jpeg_compression_level_3

- **Date** : 2026-03-18T23:11:06.677639
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9703 |
| precision_macro | 0.9665 |
| recall_macro | 0.9615 |
| f1_macro | 0.9631 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.99      0.93      0.96       319
                        Tomato___Early_blight       0.92      0.89      0.90       150
                         Tomato___Late_blight       0.90      1.00      0.95       287
                           Tomato___Leaf_Mold       0.96      0.96      0.96       143
                  Tomato___Septoria_leaf_spot       0.99      0.95      0.97       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      1.00      0.98       252
                         Tomato___Target_Spot       1.00      0.88      0.94       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.99      1.00      1.00       804
                 Tomato___Tomato_mosaic_virus       0.98      1.00      0.99        56
                             Tomato___healthy       0.97      1.00      0.98       238

                                     accuracy                           0.97      2725
                                    macro avg       0.97      0.96      0.96      2725
                                 weighted avg       0.97      0.97      0.97      2725

```
