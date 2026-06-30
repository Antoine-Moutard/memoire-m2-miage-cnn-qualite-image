# Dev Workspace

## Rôle

Ce dossier contient tout l’environnement expérimental du mémoire :
- données,
- configurations,
- scripts,
- sorties,
- comparaisons entre datasets.

## Organisation des données

### PlantVillage
Dataset principal pour l’expérimentation contrôlée.

- `data/plantvillage/raw/tomato/` : images source
- `data/plantvillage/altered/test/` : variantes dégradées du jeu de test
- `data/plantvillage/splits/` : manifests de splits
- `data/plantvillage/metadata/` : notes, comptages, informations utiles

### PlantDoc
Dataset secondaire pour la validation externe sur images terrain.

- `data/plantdoc/raw/tomato/` : images PlantDoc tomate brutes
- `data/plantdoc/filtered/` : version nettoyée / harmonisée pour l’expérience
- `data/plantdoc/splits/` : manifests de splits
- `data/plantdoc/metadata/` : notes sur le filtrage, classes retenues, exclusions

### Mappings
- `data/mappings/class_mapping_common_tomato.csv` : correspondance entre classes PlantVillage et PlantDoc
- `data/mappings/dataset_notes.md` : décisions d’alignement et limites

## Principe de reproductibilité

- ne jamais modifier `raw/`
- documenter toute transformation dans `filtered/`, `altered/` ou `metadata/`
- conserver les paramètres des expériences dans `configs/`
- enregistrer les sorties importantes dans `outputs/`