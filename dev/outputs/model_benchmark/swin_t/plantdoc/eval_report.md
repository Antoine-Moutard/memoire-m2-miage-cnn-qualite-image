# Evaluation : PlantDoc (validation externe)

- **Date** : 2026-04-28T07:02:57.172595
- **Images** : 744
- **Classes communes** : 8 / 10
- **Modele** : dev\outputs\model_benchmark\swin\best_model.pth
- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)
- **Reentrainement** : aucun

## Metriques globales

| Metrique | Valeur |
|----------|--------|
| accuracy | 0.0968 |
| precision_macro | 0.0241 |
| recall_macro | 0.1337 |
| f1_macro | 0.0404 |

## Predictions vers classes absentes de PlantDoc

| Classe predite | Nombre | % |
|---------------|--------|---|
| Tomato___Target_Spot | 2 | 0.3% |

## Classification report

```
                                        precision    recall  f1-score   support

               Tomato___Bacterial_spot       0.00      0.00      0.00       110
                 Tomato___Early_blight       0.00      0.00      0.00        88
                  Tomato___Late_blight       0.00      0.00      0.00       111
                    Tomato___Leaf_Mold       0.00      0.00      0.00        91
           Tomato___Septoria_leaf_spot       0.00      0.00      0.00       151
Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.09      0.36      0.14        76
          Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        54
                      Tomato___healthy       0.10      0.71      0.18        63

                             micro avg       0.10      0.10      0.10       744
                             macro avg       0.02      0.13      0.04       744
                          weighted avg       0.02      0.10      0.03       744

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
