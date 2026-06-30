# Évaluation : motion_blur_level_1

- **Date** : 2026-03-18T22:57:14.425015
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9655 |
| precision_macro | 0.9622 |
| recall_macro | 0.9592 |
| f1_macro | 0.9575 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.98      0.93      0.95       319
                        Tomato___Early_blight       0.79      0.97      0.87       150
                         Tomato___Late_blight       0.98      1.00      0.99       287
                           Tomato___Leaf_Mold       0.98      0.99      0.99       143
                  Tomato___Septoria_leaf_spot       0.99      0.98      0.98       266
Tomato___Spider_mites Two-spotted_spider_mite       0.93      1.00      0.96       252
                         Tomato___Target_Spot       1.00      0.74      0.85       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       1.00      1.00      1.00        56
                             Tomato___healthy       1.00      0.99      0.99       238

                                     accuracy                           0.97      2725
                                    macro avg       0.96      0.96      0.96      2725
                                 weighted avg       0.97      0.97      0.96      2725

```
