# Évaluation : messaging_recompression

- **Date** : 2026-04-27T18:48:02.852046
- **Modèle** : resnet18
- **Poids** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Images** : 2725

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7273 |
| precision_macro | 0.7942 |
| recall_macro | 0.6855 |
| f1_macro | 0.6443 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.61      0.75       319
                        Tomato___Early_blight       0.36      0.91      0.51       150
                         Tomato___Late_blight       0.56      1.00      0.72       287
                           Tomato___Leaf_Mold       0.62      0.97      0.76       143
                  Tomato___Septoria_leaf_spot       0.93      0.66      0.77       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.56      0.71       252
                         Tomato___Target_Spot       0.82      0.07      0.12       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.84      1.00      0.91       804
                 Tomato___Tomato_mosaic_virus       0.89      0.91      0.90        56
                             Tomato___healthy       1.00      0.17      0.29       238

                                     accuracy                           0.73      2725
                                    macro avg       0.79      0.69      0.64      2725
                                 weighted avg       0.82      0.73      0.69      2725

```
