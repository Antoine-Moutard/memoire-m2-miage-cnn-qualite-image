# Évaluation : downsample_upsample_level_2

- **Date** : 2026-03-18T23:13:34.754217
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.7894 |
| precision_macro | 0.8484 |
| recall_macro | 0.7540 |
| f1_macro | 0.7312 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.96      0.72      0.83       319
                        Tomato___Early_blight       0.39      0.94      0.55       150
                         Tomato___Late_blight       0.67      1.00      0.81       287
                           Tomato___Leaf_Mold       0.75      0.99      0.85       143
                  Tomato___Septoria_leaf_spot       0.93      0.75      0.83       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      0.75      0.85       252
                         Tomato___Target_Spot       0.96      0.12      0.22       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.85      1.00      0.92       804
                 Tomato___Tomato_mosaic_virus       0.98      0.93      0.95        56
                             Tomato___healthy       1.00      0.33      0.50       238

                                     accuracy                           0.79      2725
                                    macro avg       0.85      0.75      0.73      2725
                                 weighted avg       0.86      0.79      0.77      2725

```
