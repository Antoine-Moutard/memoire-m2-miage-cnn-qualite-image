# Notes sur l'alignement des datasets

## Objectif

Documenter les décisions prises pour établir la correspondance entre les classes de PlantVillage (tomate) et PlantDoc (tomate), ainsi que les exclusions éventuelles.

## Stratégie de mapping

Mapper les classes similaires entre PlantVillage et PlantDoc. Les classes présentes dans un seul des deux datasets sont mises de côté pour la validation externe : elles ne participent pas à l'évaluation croisée mais peuvent être mentionnées dans la discussion.

## PlantVillage — sous-ensemble tomate

- 10 classes (9 maladies + 1 healthy)
- 18 159 images totales
- Images en conditions contrôlées (fond uniforme)
- Noms de classes standardisés (préfixe `Tomato___`)

## PlantDoc — sous-ensemble tomate

- 9 classes tomate (8 maladies + healthy)
- 746 images totales (train + test combinés)
- Images collectées depuis Internet, conditions réelles
- Noms de classes non standardisés (espaces, ordres variables)
- Effectifs par classe de 2 à 151 images

| Classe PlantDoc | Train | Test | Total |
|----------------|-------|------|-------|
| Tomato Early blight leaf | 79 | 9 | 88 |
| Tomato leaf (healthy) | 55 | 8 | 63 |
| Tomato leaf bacterial spot | 101 | 9 | 110 |
| Tomato leaf late blight | 101 | 10 | 111 |
| Tomato leaf mosaic virus | 44 | 10 | 54 |
| Tomato leaf yellow virus | 70 | 6 | 76 |
| Tomato mold leaf | 85 | 6 | 91 |
| Tomato Septoria leaf spot | 140 | 11 | 151 |
| Tomato two spotted spider mites leaf | 2 | 0 | 2 |

## Correspondances retenues

Voir `class_mapping_common_tomato.csv`.

Règles de mapping :
- `retained = yes` : la classe existe dans les deux datasets et est utilisée pour la validation externe (8 classes, 744 images).
- `retained = no` : la classe n'a pas d'équivalent clair dans l'autre dataset ou a un effectif insuffisant ; elle est exclue de la validation croisée.

## Décisions d'exclusion

| Classe | Dataset d'origine | Raison d'exclusion |
|--------|-------------------|-------------------|
| Tomato___Target_Spot | PlantVillage uniquement | Absente de PlantDoc |
| Tomato___Spider_mites | Les deux | 2 images seulement dans PlantDoc (aucune dans le split test) ; effectif non significatif pour l'évaluation |

## Limites connues

- Les noms de classes ne sont pas identiques entre les deux datasets ; un mapping manuel est nécessaire.
- Le nombre d'images par classe dans PlantDoc est faible (54 à 151) et déséquilibré.
- L'évaluation sur PlantDoc ne porte que sur 8 classes communes sur les 10 de PlantVillage.
- PlantDoc est collecté depuis Internet : la qualité, l'annotation et la représentativité ne sont pas garanties.
- Les métriques PlantDoc (8 classes, 744 images) ne sont pas strictement comparables en valeur absolue aux métriques PlantVillage (10 classes, 2 725 images).
