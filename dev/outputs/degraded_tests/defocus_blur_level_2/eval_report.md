# Évaluation : defocus_blur_level_2

- **Date** : 2026-03-18T22:55:47.854323
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7827 |
| precision_macro | 0.8454 |
| recall_macro | 0.7473 |
| f1_macro | 0.7222 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.73      0.83       319
                        Tomato___Early_blight       0.39      0.95      0.55       150
                         Tomato___Late_blight       0.68      1.00      0.81       287
                           Tomato___Leaf_Mold       0.71      0.99      0.83       143
                  Tomato___Septoria_leaf_spot       0.93      0.72      0.81       266
Tomato___Spider_mites Two-spotted_spider_mite       0.97      0.75      0.84       252
                         Tomato___Target_Spot       0.96      0.12      0.21       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.84      1.00      0.92       804
                 Tomato___Tomato_mosaic_virus       1.00      0.93      0.96        56
                             Tomato___healthy       1.00      0.29      0.45       238

                                     accuracy                           0.78      2725
                                    macro avg       0.85      0.75      0.72      2725
                                 weighted avg       0.86      0.78      0.76      2725

```
