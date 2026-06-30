# Évaluation : high_brightness_level_3

- **Date** : 2026-03-18T23:03:28.768799
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.6521 |
| precision_macro | 0.8237 |
| recall_macro | 0.6007 |
| f1_macro | 0.5856 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.09      0.17       319
                        Tomato___Early_blight       0.33      0.78      0.46       150
                         Tomato___Late_blight       0.90      0.65      0.76       287
                           Tomato___Leaf_Mold       0.99      0.51      0.67       143
                  Tomato___Septoria_leaf_spot       0.29      1.00      0.45       266
Tomato___Spider_mites Two-spotted_spider_mite       0.99      0.59      0.74       252
                         Tomato___Target_Spot       0.95      0.09      0.16       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      0.97      0.97       804
                 Tomato___Tomato_mosaic_virus       0.81      0.86      0.83        56
                             Tomato___healthy       1.00      0.47      0.64       238

                                     accuracy                           0.65      2725
                                    macro avg       0.82      0.60      0.59      2725
                                 weighted avg       0.87      0.65      0.65      2725

```
