# Évaluation : jpeg_compression_level_4

- **Date** : 2026-03-18T23:11:55.644368
- **Images** : 2725
- **Modèle** : dev\outputs\baseline_resnet18_tomato\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.9758 |
| precision_macro | 0.9702 |
| recall_macro | 0.9720 |
| f1_macro | 0.9702 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       1.00      0.93      0.96       319
                        Tomato___Early_blight       0.85      0.96      0.90       150
                         Tomato___Late_blight       0.96      1.00      0.98       287
                           Tomato___Leaf_Mold       0.99      0.99      0.99       143
                  Tomato___Septoria_leaf_spot       0.99      0.98      0.98       266
Tomato___Spider_mites Two-spotted_spider_mite       0.98      0.98      0.98       252
                         Tomato___Target_Spot       1.00      0.89      0.94       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.98      1.00      0.99       804
                 Tomato___Tomato_mosaic_virus       0.97      1.00      0.98        56
                             Tomato___healthy       1.00      1.00      1.00       238

                                     accuracy                           0.98      2725
                                    macro avg       0.97      0.97      0.97      2725
                                 weighted avg       0.98      0.98      0.98      2725

```
