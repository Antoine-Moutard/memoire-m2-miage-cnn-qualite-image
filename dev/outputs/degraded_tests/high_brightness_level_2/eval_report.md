# Évaluation : high_brightness_level_2

- **Date** : 2026-03-18T23:02:39.412186
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.8253 |
| precision_macro | 0.8602 |
| recall_macro | 0.8006 |
| f1_macro | 0.7891 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.46      0.63       319
                        Tomato___Early_blight       0.48      0.91      0.63       150
                         Tomato___Late_blight       0.94      0.89      0.91       287
                           Tomato___Leaf_Mold       0.95      0.79      0.86       143
                  Tomato___Septoria_leaf_spot       0.50      1.00      0.67       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      0.82      0.89       252
                         Tomato___Target_Spot       0.94      0.34      0.50       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.84      0.96      0.90        56
                             Tomato___healthy       1.00      0.84      0.91       238

                                     accuracy                           0.83      2725
                                    macro avg       0.86      0.80      0.79      2725
                                 weighted avg       0.90      0.83      0.83      2725

```
