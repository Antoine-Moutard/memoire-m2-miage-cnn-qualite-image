# Evaluation : PlantDoc (validation externe)

- **Date** : 2026-03-23T21:01:04.955759
- **Images** : 744
- **Classes communes** : 8 / 10
- **Modele** : dev\outputs\resnet18_robust_augmented\best_model.pth
- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)
- **Reentrainement** : aucun

## Metriques globales

| Metrique | Valeur |
|----------|--------|
| accuracy | 0.2527 |
| precision_macro | 0.2945 |
| recall_macro | 0.2263 |
| f1_macro | 0.1872 |

## Predictions vers classes absentes de PlantDoc

| Classe predite | Nombre | % |
|---------------|--------|---|
| Tomato___Target_Spot | 2 | 0.3% |
| Tomato___Spider_mites Two-spotted_spider_mite | 2 | 0.3% |

## Classification report

```
                                        precision    recall  f1-score   support

               Tomato___Bacterial_spot       0.27      0.16      0.20       110
                 Tomato___Early_blight       0.19      0.51      0.28        88
                  Tomato___Late_blight       0.27      0.68      0.38       111
                    Tomato___Leaf_Mold       0.33      0.18      0.23        91
           Tomato___Septoria_leaf_spot       0.31      0.17      0.22       151
Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.50      0.04      0.07        76
          Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        54
                      Tomato___healthy       0.50      0.06      0.11        63

                             micro avg       0.25      0.25      0.25       744
                             macro avg       0.29      0.23      0.19       744
                          weighted avg       0.30      0.25      0.21       744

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
