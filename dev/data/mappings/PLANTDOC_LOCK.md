# Verrouillage PlantDoc — validation externe

**Date de verrouillage** : 2026-03-24 (vérification automatisée + documentation).

## Rôle méthodologique

PlantDoc sert de **validation externe** sur images réelles (hors distribution PlantVillage). Les métriques ne mesurent pas la même tâche que le test PlantVillage à 10 classes : l’évaluation porte sur **8 classes communes** et **744 images**, avec un modèle à **10 sorties** (les deux classes absentes de PlantDoc ne reçoivent aucun exemple au test).

## Sous-ensemble retenu

- **Répertoire** : `dev/data/plantdoc/filtered/`
- **Source** : fusion des dossiers `dev/data/plantdoc/raw/train/` et `raw/test/` (pas d’entraînement sur PlantDoc).
- **Total** : 744 images, 8 classes peuplées.

## Classes exclues de l’évaluation croisée

| Motif | Détail |
|--------|--------|
| `Tomato___Target_Spot` | Absente de PlantDoc. |
| `Tomato___Spider_mites Two-spotted_spider_mite` | 2 images seulement dans PlantDoc (non significatif). |

Les dossiers correspondants existent sous `filtered/` mais restent **vides**, afin de préserver les **indices de classe 0..9** identiques à `ImageFolder` sur PlantVillage.

## Mapping PlantDoc → PlantVillage

Documenté dans `class_mapping_common_tomato.csv` et `preparation_report.json`. Renommage des répertoires vers les noms de classes PlantVillage ; préfixe des fichiers `train_` / `test_` pour éviter les collisions.

## Logique 10 sorties / 8 classes évaluées

1. Le modèle produit des logits sur **10** classes (ordre alphabétique PlantVillage).
2. `ImageFolder(..., allow_empty=True)` sur `filtered/` énumère les **10** noms ; les indices 0..9 coïncident avec l’entraînement.
3. Seules les images des **8** dossiers peuplés sont chargées ; les métriques globales (accuracy, macro P/R/F1) sont calculées sur les **labels ground truth** remappés vers les indices modèle (ici identiques à ImageFolder car noms alignés).
4. Les prédictions vers Spider_mites / Target_Spot sont comptabilisées à part (`predictions_into_absent_classes` dans `eval_results.json`).

## Vérification

Exécuter :

```bash
python dev/scripts/verify_plantdoc_lock.py
```

Un code de sortie 0 confirme la cohérence effectifs disque / rapport, dossiers vides attendus, ordre des classes.

## Limites assumées

- Effectifs faibles et variables par classe (54–151).
- Images web : qualité et étiquetage non contrôlés.
- Comparaison numérique directe avec le test PlantVillage (10 classes, 2 725 images) : **non strictement homogène** ; les tendances et confusions restent interprétables si cette limite est rappelée.
