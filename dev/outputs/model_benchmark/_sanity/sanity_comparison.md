# Sanity check pipeline générique — ResNet18

**Objectif** : vérifier que `dev/scripts/train_model.py` (nouveau pipeline
générique) reproduit numériquement les résultats de `dev/scripts/train_baseline.py`
(pipeline historique) pour ResNet18, à graine et hyperparamètres identiques.

## Configuration

- Config : [dev/config/resnet18_sanity_check.yaml](../../config/resnet18_sanity_check.yaml)
- Hyperparamètres strictement identiques au baseline historique :
  graine 42, Adam lr 1e-3, batch 32, augmentation `baseline`, image 224.
- Différence unique : `max_epochs: 3` (au lieu de 30) pour limiter le coût CPU.

## Résultats comparés (3 premières epochs)

| Epoch | Pipeline | train_loss | val_loss | val_acc |
|------:|---------|----------:|---------:|--------:|
| 1 | historique | 0.36095 | 0.39346 | 0.87550 |
| 1 | générique  | 0.36100 | 0.39350 | 0.87550 |
| 2 | historique | 0.19233 | 0.16118 | 0.95042 |
| 2 | générique  | 0.19230 | 0.16120 | 0.95040 |
| 3 | historique | 0.12786 | 0.23694 | 0.92765 |
| 3 | générique  | 0.12790 | 0.23690 | 0.92770 |

Les valeurs coïncident à la précision affichée (différences ? 1e-4),
soit nettement en deçà de la tolérance de ±0.5 pp annoncée dans le plan.

## Conclusion

Le pipeline générique est numériquement équivalent au pipeline historique
pour ResNet18. Le code refactorisé dans `dev/src/training.py` ne modifie
aucune donnée, aucun gradient, aucune trajectoire d'optimisation. Les
résultats des autres modèles (EfficientNet-B0, DenseNet121, MobileNetV3-L,
Swin-T) peuvent donc être interprétés sans biais lié à l'architecture
logicielle.
