# Évaluation : defocus_blur_level_3

- **Date** : 2026-03-18T22:56:31.541034
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.6895 |
| precision_macro | 0.8025 |
| recall_macro | 0.6375 |
| f1_macro | 0.5957 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.63      0.76       319
                        Tomato___Early_blight       0.43      0.85      0.57       150
                         Tomato___Late_blight       0.53      0.99      0.69       287
                           Tomato___Leaf_Mold       0.58      0.97      0.72       143
                  Tomato___Septoria_leaf_spot       0.87      0.50      0.64       266
Tomato___Spider_mites Two-spotted_spider_mite       1.00      0.45      0.62       252
                         Tomato___Target_Spot       1.00      0.02      0.05       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.74      1.00      0.85       804
                 Tomato___Tomato_mosaic_virus       0.92      0.86      0.89        56
                             Tomato___healthy       1.00      0.09      0.17       238

                                     accuracy                           0.69      2725
                                    macro avg       0.80      0.64      0.60      2725
                                 weighted avg       0.80      0.69      0.64      2725

```
