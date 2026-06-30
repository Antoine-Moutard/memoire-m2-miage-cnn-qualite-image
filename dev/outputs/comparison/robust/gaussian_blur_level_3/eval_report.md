# Évaluation : robust_gaussian_blur_level_3

- **Date** : 2026-03-23T20:58:03.002887
- **Images** : 2725
- **Modèle** : dev\outputs\resnet18_robust_augmented\best_model.pth

## Métriques globales

| Métrique | Valeur |
|----------|--------|
| accuracy | 0.8044 |
| precision_macro | 0.8300 |
| recall_macro | 0.7826 |
| f1_macro | 0.7747 |

## Classification report

```
                                               precision    recall  f1-score   support

                      Tomato___Bacterial_spot       0.84      0.69      0.76       319
                        Tomato___Early_blight       0.86      0.77      0.81       150
                         Tomato___Late_blight       0.91      0.77      0.84       287
                           Tomato___Leaf_Mold       0.37      0.99      0.54       143
                  Tomato___Septoria_leaf_spot       0.83      0.47      0.60       266
Tomato___Spider_mites Two-spotted_spider_mite       0.66      0.95      0.78       252
                         Tomato___Target_Spot       0.91      0.46      0.61       210
       Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.94      0.98      0.96       804
                 Tomato___Tomato_mosaic_virus       0.98      0.93      0.95        56
                             Tomato___healthy       0.99      0.82      0.90       238

                                     accuracy                           0.80      2725
                                    macro avg       0.83      0.78      0.77      2725
                                 weighted avg       0.86      0.80      0.81      2725

```
