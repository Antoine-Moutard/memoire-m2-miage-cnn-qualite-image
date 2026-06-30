# Impact de la qualité des images sur les performances d'un CNN pour la détection de maladies foliaires de la tomate

Mémoire de Master 2 MIAGE - Paris 1 Panthéon Sorbonne

---

## Question de recherche

Dans quelle mesure le flou, les variations de luminosité et les altérations visuelles dans les images de feuilles de tomate du dataset PlantVillage affectent-ils les performances d'un réseau de neurones convolutionnel (CNN) pour la classification de maladies foliaires ?

---

## Objectif

Ce travail mesure de manière contrôlée l'effet de plusieurs familles de dégradations visuelles sur les performances d'un modèle CNN de classification d'images de maladies foliaires de la tomate.

La logique centrale est la suivante :

1. entraîner un modèle de référence sur des images propres (PlantVillage) ;
2. conserver ce modèle fixe et l'évaluer sur des variantes dégradées du jeu de test ;
3. observer comment les performances évoluent selon le type et l'intensité des dégradations ;
4. confronter le modèle à des images terrain réelles (PlantDoc) comme validation externe.

---

## Hypothèse générale

Les performances du modèle diminuent lorsque la qualité visuelle des images se dégrade. Certaines familles de dégradation ont un impact plus marqué que d'autres, selon leur nature et leur effet sur les indices visuels discriminants.

---

## Datasets

### PlantVillage (cadre expérimental principal)

Dataset de référence pour la classification de maladies foliaires en conditions contrôlées.

- Source : [PlantVillage Dataset — Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)
- Sous-ensemble utilisé : **tomate uniquement** (10 classes)
- Rôle : entraînement du modèle de référence, génération des dégradations synthétiques, évaluation contrôlée

Les images complètes ne sont pas versionnées (trop volumineuses). Un échantillon illustratif est disponible dans `dev/data/samples/plantvillage_clean/`.

### PlantDoc (validation externe)

Dataset de maladies foliaires en conditions terrain, utilisé pour tester la généralisation du modèle.

- Source : [PlantDoc — Singh et al., 2020](https://github.com/pratikkayal/PlantDoc-Dataset)
- Rôle : validation externe uniquement (aucun entraînement sur PlantDoc)

Les images complètes ne sont pas versionnées. Un échantillon illustratif est disponible dans `dev/data/samples/plantdoc/`.

---

## Protocole expérimental

### Niveau 1 — Baseline propre

Entraînement du modèle de référence (ResNet18, pré-entraîné ImageNet) sur PlantVillage. Évaluation sur le jeu de test propre. Établissement d'une référence de performance.

### Niveau 2 — Tests sur images dégradées (contrôlés)

Le modèle baseline est évalué sur des variantes dégradées du jeu de test PlantVillage. Les dégradations sont appliquées uniquement à l'évaluation, sans toucher à l'entraînement.

**Familles de dégradation étudiées :**

| Famille | Conditions |
|---|---|
| Netteté / optique | gaussian blur (L1–L3), defocus blur (L1–L3), motion blur (L1–L3) |
| Exposition / lumière | low brightness (L1–L3), high brightness (L1–L3), low contrast (L1–L3) |
| Compression / résolution | JPEG compression (L1–L4), downsample-upsample (L1–L3) |
| Bruit capteur | gaussian noise (L1–L3) |
| Profils composites réalistes | smartphone low-light, handheld motion, messaging recompression |

Un échantillon d'images dégradées (une image par condition, classe `Tomato___healthy`) est disponible dans `dev/data/samples/plantvillage_degraded/`.

### Niveau 3 — Validation externe terrain

Le même modèle baseline est évalué sur PlantDoc, sans ré-entraînement ni adaptation.

### Phase complémentaire — Comparaison inter-architectures

Cinq architectures ont été comparées sur le même protocole (splits stratifiés identiques, graines fixées, mêmes conditions de dégradation réduites) :

| Modèle | Famille |
|---|---|
| ResNet18 | CNN résiduel (modèle de référence) |
| EfficientNet-B0 | CNN à scaling composé |
| DenseNet121 | CNN à connectivité dense |
| MobileNetV3-Large | CNN mobile-first |
| Swin-T | Vision Transformer hiérarchique |

**Note** : Swin-T n'a pas convergé sous le protocole commun (hyperparamètres non adaptés à un Vision Transformer). Ce résultat est documenté comme limite du protocole, pas comme mesure de robustesse de l'architecture.

---

## Modèle de référence

- Architecture : **ResNet18** (pré-entraîné ImageNet, via `torchvision.models`)
- Optimiseur : Adam, LR 1e-3, batch size 32
- Arrêt précoce : patience 5 sur `val_loss`, max 30 epochs
- Résolution d'entrée : 224×224

---

## Organisation du dépôt

```
.
├── dev/
│   ├── config/             # Fichiers YAML de configuration des expériences
│   ├── data/
│   │   ├── mappings/       # Correspondances de classes PlantVillage ↔ PlantDoc
│   │   ├── plantvillage/   # Splits (CSV/JSON), métadonnées (images non versionnées)
│   │   ├── plantdoc/       # Splits, métadonnées, données filtrées (images non versionnées)
│   │   └── samples/        # Échantillon illustratif (~67 images)
│   │       ├── plantvillage_clean/     # 2 images par classe (10 classes)
│   │       ├── plantvillage_degraded/  # 1 image par condition de dégradation (31 conditions)
│   │       └── plantdoc/               # 2 images par classe disponible
│   ├── outputs/            # Résultats des expériences
│   │   ├── baseline/       # Résultats ResNet18 baseline
│   │   ├── resnet18_robust_augmented/  # Résultats ResNet18 avec augmentation robuste
│   │   ├── model_benchmark/            # Comparaison inter-architectures
│   │   ├── analysis/                   # Analyses comparatives
│   │   ├── degraded_tests/             # Résultats par condition de dégradation
│   │   └── figures/                    # Figures de résultats (PNG, PDF, SVG)
│   ├── scripts/            # Scripts d'expérimentation
│   └── src/                # Modules partagés (training, evaluation, models_factory)
├── requirements.txt
└── README.md
```

---

## Résultats et figures

Les résultats numériques (accuracy, F1-score macro, matrices de confusion, comparaisons par classe) sont disponibles dans `dev/outputs/` sous forme de fichiers CSV, JSON et rapports Markdown.

Les figures de résultats sont disponibles dans `dev/outputs/figures/` :

| Figure | Description |
|---|---|
| `fig_baseline_all_degradations_f1` | F1-score macro du baseline sur toutes les conditions de dégradation |
| `fig_degradation_family_summary` | Synthèse par famille de dégradation |
| `fig_degradation_taxonomy` | Taxonomie des dégradations étudiées |
| `fig_three_level_summary` | Résumé des trois niveaux d'évaluation |
| `fig_training_baseline_vs_robust` | Courbes d'entraînement baseline vs robustifié |
| `fig_baseline_vs_robust_key_conditions` | Comparaison baseline / robustifié sur conditions critiques |
| `fig_benchmark_models_conditions` | Comparaison inter-architectures par condition |
| `fig_class_fragility_avg_f1_drop` | Fragilité par classe (chute moyenne de F1) |
| `fig_confusion_baseline_clean_test` | Matrice de confusion — test propre |
| `fig_confusion_baseline_low_brightness_l3` | Matrice de confusion — low brightness niveau 3 |
| `fig_confusion_baseline_plantdoc` | Matrice de confusion — PlantDoc |
| `fig_protocol_overview` | Schéma du protocole expérimental |

---

## Reproduction

### Installation

```bash
pip install -r requirements.txt
```

### Données

Télécharger PlantVillage (sous-ensemble tomate) depuis [Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset) et placer les images dans `dev/data/plantvillage/raw/`.

Télécharger PlantDoc depuis [GitHub](https://github.com/pratikkayal/PlantDoc-Dataset) et placer les images dans `dev/data/plantdoc/raw/`.

### Pipeline

```bash
# 1. Préparer les splits stratifiés PlantVillage
python dev/scripts/prepare_splits.py

# 2. Préparer les données PlantDoc filtrées
python dev/scripts/prepare_plantdoc.py

# 3. Générer les images de test dégradées
python dev/scripts/generate_degraded_tests.py

# 4. Entraîner le modèle de référence (ResNet18)
python dev/scripts/train_baseline.py --config dev/config/baseline.yaml

# 5. Évaluer sur toutes les conditions (propre + dégradées + PlantDoc)
python dev/scripts/run_all_evaluations.py

# 6. Comparer les architectures (phase complémentaire)
python dev/scripts/run_model_benchmark.py
python dev/scripts/compare_models.py
```

Les configurations des expériences sont dans `dev/config/`. Les sorties sont écrites dans `dev/outputs/`.

---

## Métriques

- Accuracy globale
- F1-score macro
- Précision et rappel par classe
- Matrice de confusion

---

## Limites du protocole

- Les dégradations sont synthétiques et ne reproduisent pas exactement les conditions terrain.
- La comparaison inter-architectures repose sur une seule graine par modèle (pas de réplication multi-graines).
- Swin-T n'a pas convergé sous le protocole commun ; ses résultats ne constituent pas une mesure valide de sa robustesse.
- PlantDoc est utilisé uniquement en validation externe (pas de fine-tuning) ; la correspondance de classes est partielle.
