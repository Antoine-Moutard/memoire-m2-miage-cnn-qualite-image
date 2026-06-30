# Évaluation : gaussian_blur_level_1

- **Date** : 2026-03-18T22:53:11.406909
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.8628 |
| precision_macro | 0.8853 |
| recall_macro | 0.8401 |
| f1_macro | 0.8266 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.82      0.89       319
                        Tomato___Early_blight       0.44      0.97      0.60       150
                         Tomato___Late_blight       0.81      1.00      0.89       287
                           Tomato___Leaf_Mold       0.84      0.99      0.91       143
                  Tomato___Septoria_leaf_spot       0.97      0.87      0.92       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.88      0.92       252
                         Tomato___Target_Spot       0.98      0.31      0.47       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.93      1.00      0.96       804
                 Tomato___Tomato_mosaic_virus       0.96      0.98      0.97        56
                             Tomato___healthy       1.00      0.58      0.73       238

                                     accuracy                           0.86      2725
                                    macro avg       0.89      0.84      0.83      2725
                                 weighted avg       0.91      0.86      0.86      2725

```
