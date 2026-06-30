# Évaluation : low_brightness_level_2

- **Date** : 2026-03-18T23:00:09.961278
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.8095 |
| precision_macro | 0.8315 |
| recall_macro | 0.7318 |
| f1_macro | 0.7158 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.69      0.89      0.78       319
                        Tomato___Early_blight       0.52      0.80      0.63       150
                         Tomato___Late_blight       0.65      1.00      0.79       287
                           Tomato___Leaf_Mold       0.67      0.93      0.78       143
                  Tomato___Septoria_leaf_spot       1.00      0.29      0.44       266
Tomato___Spider_mites Two-spotted_spider_mite       0.86      0.88      0.87       252
                         Tomato___Target_Spot       0.98      0.24      0.38       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      0.99      0.99       804
                 Tomato___Tomato_mosaic_virus       1.00      0.39      0.56        56
                             Tomato___healthy       0.96      0.92      0.94       238

                                     accuracy                           0.81      2725
                                    macro avg       0.83      0.73      0.72      2725
                                 weighted avg       0.86      0.81      0.79      2725

```
