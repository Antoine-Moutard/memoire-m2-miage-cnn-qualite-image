# Évaluation : gaussian_blur_level_3

- **Date** : 2026-04-27T23:03:40.256401
- **Modèle** : efficientnet_b0
- **Poids** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.4095 |
| precision_macro | 0.6296 |
| recall_macro | 0.3232 |
| f1_macro | 0.2795 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.00      0.00      0.00       319
                        Tomato___Early_blight       0.50      0.01      0.01       150
                         Tomato___Late_blight       0.15      0.84      0.26       287
                           Tomato___Leaf_Mold       1.00      0.07      0.13       143
                  Tomato___Septoria_leaf_spot       0.88      0.49      0.63       266
Tomato___Spider_mites Two-spotted_spider_mite       0.60      0.01      0.02       252
                         Tomato___Target_Spot       1.00      0.04      0.08       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.76      0.82      0.79       804
                 Tomato___Tomato_mosaic_virus       0.67      0.89      0.76        56
                             Tomato___healthy       0.74      0.06      0.11       238

                                     accuracy                           0.41      2725
                                    macro avg       0.63      0.32      0.28      2725
                                 weighted avg       0.62      0.41      0.36      2725

```
