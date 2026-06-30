# Évaluation : defocus_blur_level_1

- **Date** : 2026-03-18T22:55:07.959237
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9416 |
| precision_macro | 0.9399 |
| recall_macro | 0.9323 |
| f1_macro | 0.9281 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.98      0.89      0.94       319
                        Tomato___Early_blight       0.62      0.97      0.76       150
                         Tomato___Late_blight       0.93      1.00      0.97       287
                           Tomato___Leaf_Mold       0.97      0.99      0.98       143
                  Tomato___Septoria_leaf_spot       0.99      0.97      0.98       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.96      0.96       252
                         Tomato___Target_Spot       0.99      0.65      0.78       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.97      1.00      0.98       804
                 Tomato___Tomato_mosaic_virus       0.98      1.00      0.99        56
                             Tomato___healthy       1.00      0.89      0.94       238

                                     accuracy                           0.94      2725
                                    macro avg       0.94      0.93      0.93      2725
                                 weighted avg       0.95      0.94      0.94      2725

```
