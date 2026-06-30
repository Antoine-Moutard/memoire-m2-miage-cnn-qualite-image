# Évaluation : robust_low_contrast_level_2

- **Date** : 2026-03-23T21:00:22.377460
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9732 |
| precision_macro | 0.9642 |
| recall_macro | 0.9637 |
| f1_macro | 0.9633 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.98      0.99      0.98       319
                        Tomato___Early_blight       0.93      0.85      0.89       150
                         Tomato___Late_blight       0.97      0.98      0.98       287
                           Tomato___Leaf_Mold       0.96      0.97      0.97       143
                  Tomato___Septoria_leaf_spot       0.97      0.98      0.97       266
Tomato___Spider_mites Two-spotted_spider_mite       0.92      1.00      0.95       252
                         Tomato___Target_Spot       0.98      0.90      0.94       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       1.00      0.99      0.99       804
                 Tomato___Tomato_mosaic_virus       0.95      0.98      0.96        56
                             Tomato___healthy       1.00      1.00      1.00       238

                                     accuracy                           0.97      2725
                                    macro avg       0.96      0.96      0.96      2725
                                 weighted avg       0.97      0.97      0.97      2725

```
