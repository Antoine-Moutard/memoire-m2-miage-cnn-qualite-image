# Évaluation : robust_smartphone_low_light

- **Date** : 2026-03-23T20:59:12.389815
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5927 |
| precision_macro | 0.6487 |
| recall_macro | 0.4510 |
| f1_macro | 0.4008 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.47      0.70      0.56       319
                        Tomato___Early_blight       0.35      0.72      0.47       150
                         Tomato___Late_blight       0.45      0.93      0.61       287
                           Tomato___Leaf_Mold       0.63      0.52      0.57       143
                  Tomato___Septoria_leaf_spot       1.00      0.01      0.02       266
Tomato___Spider_mites Two-spotted_spider_mite       0.89      0.47      0.61       252
                         Tomato___Target_Spot       1.00      0.00      0.01       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.74      0.96      0.84       804
                 Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        56
                             Tomato___healthy       0.96      0.18      0.31       238

                                     accuracy                           0.59      2725
                                    macro avg       0.65      0.45      0.40      2725
                                 weighted avg       0.71      0.59      0.52      2725

```
