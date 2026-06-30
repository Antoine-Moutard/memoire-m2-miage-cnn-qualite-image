# Évaluation : downsample_upsample_level_1

- **Date** : 2026-03-18T23:12:46.063799
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9204 |
| precision_macro | 0.9248 |
| recall_macro | 0.9077 |
| f1_macro | 0.9018 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.98      0.88      0.92       319
                        Tomato___Early_blight       0.54      0.98      0.70       150
                         Tomato___Late_blight       0.91      1.00      0.95       287
                           Tomato___Leaf_Mold       0.95      0.99      0.97       143
                  Tomato___Septoria_leaf_spot       0.98      0.96      0.97       266
Tomato___Spider_mites Two-spotted_spider_mite       0.96      0.94      0.95       252
                         Tomato___Target_Spot       0.98      0.54      0.70       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.96      1.00      0.98       804
                 Tomato___Tomato_mosaic_virus       0.98      1.00      0.99        56
                             Tomato___healthy       1.00      0.79      0.88       238

                                     accuracy                           0.92      2725
                                    macro avg       0.92      0.91      0.90      2725
                                 weighted avg       0.94      0.92      0.92      2725

```
