# Evaluation : PlantDoc (validation externe)

- **Date** : 2026-04-27T23:05:50.504418
- **Images** : 744
- **Classes communes** : 8 / 10
- **Modele** : dev\outputs\model_benchmark\efficientnet_b0\best_model.pth
- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)
- **Reentrainement** : aucun

## Metriques globales

| Metrique | Valeur |
|----------|--------|
| accuracy | 0.2930 |
| precision_macro | 0.2794 |
| recall_macro | 0.2772 |
| f1_macro | 0.2125 |

## Classification report

```
                                        precision    recall  f1-score   support

               Tomato___Bacterial_spot       0.40      0.02      0.03       110
                 Tomato___Early_blight       0.18      0.58      0.27        88
                  Tomato___Late_blight       0.27      0.67      0.39       111
                    Tomato___Leaf_Mold       0.25      0.04      0.07        91
           Tomato___Septoria_leaf_spot       0.61      0.24      0.34       151
Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.53      0.67      0.59        76
          Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        54
                      Tomato___healthy       0.00      0.00      0.00        63

                              accuracy                           0.29       744
                             macro avg       0.28      0.28      0.21       744
                          weighted avg       0.33      0.29      0.23       744

```

## Mapping des classes

| Classe PlantVillage | Indice modele | Present dans PlantDoc |
|--------------------|--------------|-----------------------|
| Tomato___Bacterial_spot | 0 | oui |
| Tomato___Early_blight | 1 | oui |
| Tomato___Late_blight | 2 | oui |
| Tomato___Leaf_Mold | 3 | oui |
| Tomato___Septoria_leaf_spot | 4 | oui |
| Tomato___Spider_mites Two-spotted_spider_mite | 5 | oui |
| Tomato___Target_Spot | 6 | oui |
| Tomato___Tomato_Yellow_Leaf_Curl_Virus | 7 | oui |
| Tomato___Tomato_mosaic_virus | 8 | oui |
| Tomato___healthy | 9 | oui |
