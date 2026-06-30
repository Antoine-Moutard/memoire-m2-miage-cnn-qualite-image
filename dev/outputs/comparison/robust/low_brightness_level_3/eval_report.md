# Évaluation : robust_low_brightness_level_3

- **Date** : 2026-03-23T20:57:28.752581
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5846 |
| precision_macro | 0.5907 |
| recall_macro | 0.4499 |
| f1_macro | 0.4120 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.40      0.65      0.49       319
                        Tomato___Early_blight       0.43      0.63      0.51       150
                         Tomato___Late_blight       0.37      0.99      0.54       287
                           Tomato___Leaf_Mold       0.98      0.38      0.55       143
                  Tomato___Septoria_leaf_spot       1.00      0.02      0.04       266
Tomato___Spider_mites Two-spotted_spider_mite       0.95      0.76      0.84       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.78      0.89      0.83       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       1.00      0.19      0.32       238

                                     accuracy                           0.58      2725
                                    macro avg       0.59      0.45      0.41      2725
                                 weighted avg       0.66      0.58      0.53      2725

```
