# Evaluation : PlantDoc (validation externe)

- **Date** : 2026-04-27T18:49:04.438313
- **Images** : 744
- **Classes communes** : 8 / 10
- **Modele** : dev\outputs\model_benchmark\resnet18\best_model.pth
- **Pipeline** : meme transforms que PlantVillage (Resize 256, CenterCrop 224, normalisation ImageNet)
- **Reentrainement** : aucun

## Metriques globales

| Metrique | Valeur |
|----------|--------|
| accuracy | 0.2742 |
| precision_macro | 0.2320 |
| recall_macro | 0.2198 |
| f1_macro | 0.1640 |

## Predictions vers classes absentes de PlantDoc

| Classe predite | Nombre | % |
|---------------|--------|---|
| Tomato___Spider_mites Two-spotted_spider_mite | 1 | 0.1% |

## Classification report

```
                                        precision    recall  f1-score   support

               Tomato___Bacterial_spot       0.36      0.04      0.07       110
                 Tomato___Early_blight       0.17      0.36      0.23        88
                  Tomato___Late_blight       0.32      0.74      0.45       111
                    Tomato___Leaf_Mold       0.33      0.08      0.12        91
           Tomato___Septoria_leaf_spot       0.29      0.50      0.37       151
Tomato___Tomato_Yellow_Leaf_Curl_Virus       0.38      0.04      0.07        76
          Tomato___Tomato_mosaic_virus       0.00      0.00      0.00        54
                      Tomato___healthy       0.00      0.00      0.00        63

                             micro avg       0.27      0.27      0.27       744
                             macro avg       0.23      0.22      0.16       744
                          weighted avg       0.26      0.27      0.20       744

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
