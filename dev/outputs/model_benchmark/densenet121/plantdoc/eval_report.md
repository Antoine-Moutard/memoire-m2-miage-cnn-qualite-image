# Evaluation : PlantDoc (validation externe)

- **Date** : 2026-04-28T19:07:51.220883
- **Images** : 744
- **Classes communes** : 8 / 10
- **Modele** : dev\outputs\model_benchmark\densenet121\best_model.pth
- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)
- **Reentrainement** : aucun

## Metriques globales

| Metrique | Valeur |
|----------|--------|
| accuracy | 0.2621 |
| precision_macro | 0.2079 |
| recall_macro | 0.2110 |
| f1_macro | 0.1645 |

## Classification report

```
                                        precision    recall  f1-score   support

               Tomato___Bacterial_spot       0.15      0.08      0.11       110
                 Tomato___Early_blight       0.19      0.20      0.20        88
                  Tomato___Late_blight       0.26      0.83      0.39       111
                    Tomato___Leaf_Mold       0.16      0.04      0.07        91
           Tomato___Septoria_leaf_spot       0.34      0.42      0.37       151
Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.57      0.11      0.18        76
          Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        54
                      Tomato___healthy       0.00      0.00      0.00        63

                              accuracy                           0.26       744
                             macro avg       0.21      0.21      0.16       744
                          weighted avg       0.23      0.26      0.20       744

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
