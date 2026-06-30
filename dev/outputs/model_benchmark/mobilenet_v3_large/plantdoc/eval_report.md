# Evaluation : PlantDoc (validation externe)

- **Date** : 2026-04-28T23:51:21.480394
- **Images** : 744
- **Classes communes** : 8 / 10
- **Modele** : dev\outputs\model_benchmark\mobilenetv3_large\best_model.pth
- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)
- **Reentrainement** : aucun

## Metriques globales

| Metrique | Valeur |
|----------|--------|
| accuracy | 0.3401 |
| precision_macro | 0.2350 |
| recall_macro | 0.2858 |
| f1_macro | 0.2362 |

## Predictions vers classes absentes de PlantDoc

| Classe predite | Nombre | % |
|---------------|--------|---|
| Tomato___Target_Spot | 3 | 0.4% |

## Classification report

```
                                        precision    recall  f1-score   support

               Tomato___Bacterial_spot       0.00      0.00      0.00       110
                 Tomato___Early_blight       0.18      0.39      0.24        88
                  Tomato___Late_blight       0.45      0.40      0.42       111
                    Tomato___Leaf_Mold       0.53      0.21      0.30        91
           Tomato___Septoria_leaf_spot       0.40      0.77      0.52       151
Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.32      0.53      0.40        76
          Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        54
                      Tomato___healthy       0.00      0.00      0.00        63

                             micro avg       0.34      0.34      0.34       744
                             macro avg       0.23      0.29      0.24       744
                          weighted avg       0.27      0.34      0.28       744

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
