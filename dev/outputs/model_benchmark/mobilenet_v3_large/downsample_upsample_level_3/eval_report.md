# Évaluation : downsample_upsample_level_3

- **Date** : 2026-04-28T23:50:10.210939
- **Modèle** : mobilenet_v3_large
- **Poids** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.5798 |
| precision_macro | 0.6572 |
| recall_macro | 0.5605 |
| f1_macro | 0.4939 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.00      0.00      0.00       319
                        Tomato___Early_blight       0.64      0.53      0.58       150
                         Tomato___Late_blight       1.00      0.15      0.26       287
                           Tomato___Leaf_Mold       0.29      0.97      0.44       143
                  Tomato___Septoria_leaf_spot       0.89      0.06      0.12       266
Tomato___Spider_mites Two-spotted_spider_mite       0.94      0.37      0.53       252
                         Tomato___Target_Spot       0.49      0.94      0.64       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.61      0.99      0.75       804
                 Tomato___Tomato_mosaic_virus       0.72      0.91      0.80        56
                             Tomato___healthy       1.00      0.68      0.81       238

                                     accuracy                           0.58      2725
                                    macro avg       0.66      0.56      0.49      2725
                                 weighted avg       0.65      0.58      0.50      2725

```
