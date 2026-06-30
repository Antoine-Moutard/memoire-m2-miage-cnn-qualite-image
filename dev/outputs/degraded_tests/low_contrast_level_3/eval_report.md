# Évaluation : low_contrast_level_3

- **Date** : 2026-03-18T23:05:59.272814
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7262 |
| precision_macro | 0.7938 |
| recall_macro | 0.5933 |
| f1_macro | 0.5808 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.62      0.89      0.73       319
                        Tomato___Early_blight       0.69      0.48      0.57       150
                         Tomato___Late_blight       0.41      1.00      0.58       287
                           Tomato___Leaf_Mold       0.72      0.72      0.72       143
                  Tomato___Septoria_leaf_spot       0.98      0.42      0.59       266
Tomato___Spider_mites Two-spotted_spider_mite       0.82      0.46      0.59       252
                         Tomato___Target_Spot       0.82      0.04      0.08       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.96      0.96      0.96       804
                 Tomato___Tomato_mosaic_virus       1.00      0.04      0.07        56
                             Tomato___healthy       0.93      0.91      0.92       238

                                     accuracy                           0.73      2725
                                    macro avg       0.79      0.59      0.58      2725
                                 weighted avg       0.81      0.73      0.70      2725

```
