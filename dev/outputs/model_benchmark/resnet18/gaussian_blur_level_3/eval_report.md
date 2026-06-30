# Évaluation : gaussian_blur_level_3

- **Date** : 2026-04-27T18:46:09.590564
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5626 |
| precision_macro | 0.6658 |
| recall_macro | 0.4380 |
| f1_macro | 0.4081 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.95      0.52      0.67       319
                        Tomato___Early_blight       0.63      0.44      0.52       150
                         Tomato___Late_blight       0.34      0.95      0.51       287
                           Tomato___Leaf_Mold       0.50      0.82      0.62       143
                  Tomato___Septoria_leaf_spot       0.80      0.29      0.43       266
Tomato___Spider_mites Two-spotted_spider_mite       0.86      0.05      0.09       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.62      1.00      0.77       804
                 Tomato___Tomato_mosaic_virus       0.94      0.30      0.46        56
                             Tomato___healthy       1.00      0.01      0.02       238

                                     accuracy                           0.56      2725
                                    macro avg       0.67      0.44      0.41      2725
                                 weighted avg       0.66      0.56      0.48      2725

```
