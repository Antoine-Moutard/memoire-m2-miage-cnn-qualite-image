# Évaluation : downsample_upsample_level_3

- **Date** : 2026-04-28T19:03:24.471473
- **Modèle** : densenet121
- **Poids** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.4484 |
| precision_macro | 0.5686 |
| recall_macro | 0.2800 |
| f1_macro | 0.2880 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.82      0.11      0.20       319
                        Tomato___Early_blight       1.00      0.15      0.26       150
                         Tomato___Late_blight       0.58      0.69      0.63       287
                           Tomato___Leaf_Mold       1.00      0.37      0.54       143
                  Tomato___Septoria_leaf_spot       0.91      0.39      0.54       266
Tomato___Spider_mites Two-spotted_spider_mite       0.00      0.00      0.00       252
                         Tomato___Target_Spot       0.00      0.00      0.00       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.37      1.00      0.55       804
                 Tomato___Tomato_mosaic_virus       1.00      0.09      0.16        56
                             Tomato___healthy       0.00      0.00      0.00       238

                                     accuracy                           0.45      2725
                                    macro avg       0.57      0.28      0.29      2725
                                 weighted avg       0.48      0.45      0.35      2725

```
