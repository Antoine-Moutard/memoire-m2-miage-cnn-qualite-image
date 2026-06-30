# Évaluation : gaussian_blur_level_2

- **Date** : 2026-03-18T22:53:49.959133
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.6488 |
| precision_macro | 0.7878 |
| recall_macro | 0.5766 |
| f1_macro | 0.5435 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.61      0.74       319
                        Tomato___Early_blight       0.48      0.71      0.57       150
                         Tomato___Late_blight       0.45      0.99      0.62       287
                           Tomato___Leaf_Mold       0.55      0.92      0.69       143
                  Tomato___Septoria_leaf_spot       0.82      0.41      0.54       266
Tomato___Spider_mites Two-spotted_spider_mite       0.99      0.34      0.50       252
                         Tomato___Target_Spot       1.00      0.00      0.01       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.70      1.00      0.82       804
                 Tomato___Tomato_mosaic_virus       0.93      0.73      0.82        56
                             Tomato___healthy       1.00      0.06      0.12       238

                                     accuracy                           0.65      2725
                                    macro avg       0.79      0.58      0.54      2725
                                 weighted avg       0.78      0.65      0.59      2725

```
