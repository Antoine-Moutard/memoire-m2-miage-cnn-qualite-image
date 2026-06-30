# Évaluation : robust_downsample_upsample_level_3

- **Date** : 2026-03-23T20:58:37.596695
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.8730 |
| precision_macro | 0.8796 |
| recall_macro | 0.8588 |
| f1_macro | 0.8514 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.92      0.81      0.86       319
                        Tomato___Early_blight       0.89      0.83      0.86       150
                         Tomato___Late_blight       0.98      0.84      0.90       287
                           Tomato___Leaf_Mold       0.45      0.99      0.61       143
                  Tomato___Septoria_leaf_spot       0.88      0.61      0.72       266
Tomato___Spider_mites Two-spotted_spider_mite       0.80      0.98      0.88       252
                         Tomato___Target_Spot       0.94      0.63      0.75       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.96      0.99      0.97       804
                 Tomato___Tomato_mosaic_virus       0.98      0.98      0.98        56
                             Tomato___healthy       1.00      0.93      0.96       238

                                     accuracy                           0.87      2725
                                    macro avg       0.88      0.86      0.85      2725
                                 weighted avg       0.91      0.87      0.88      2725

```
