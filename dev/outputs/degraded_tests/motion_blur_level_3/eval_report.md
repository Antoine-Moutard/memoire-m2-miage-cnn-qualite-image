# Évaluation : motion_blur_level_3

- **Date** : 2026-03-18T22:58:40.831733
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.8807 |
| precision_macro | 0.8991 |
| recall_macro | 0.8561 |
| f1_macro | 0.8464 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.94      0.85      0.89       319
                        Tomato___Early_blight       0.49      0.98      0.66       150
                         Tomato___Late_blight       0.87      0.99      0.93       287
                           Tomato___Leaf_Mold       0.83      0.99      0.90       143
                  Tomato___Septoria_leaf_spot       0.98      0.89      0.93       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.87      0.91       252
                         Tomato___Target_Spot       1.00      0.29      0.45       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.92      1.00      0.96       804
                 Tomato___Tomato_mosaic_virus       1.00      0.93      0.96        56
                             Tomato___healthy       1.00      0.77      0.87       238

                                     accuracy                           0.88      2725
                                    macro avg       0.90      0.86      0.85      2725
                                 weighted avg       0.91      0.88      0.87      2725

```
