# Mini-Projet 4 — Système de Recherche d'Information Biomédicale

Système de recherche d'information pour corpus biomédical PubMed avec index inversé, modèle TF-IDF, et feedback de pertinence Rocchio.

## 🎯 Objectifs

- Construire un index inversé et un modèle vectoriel TF-IDF
- Exécuter des requêtes et classer les documents par similarité cosinus
- Évaluer avec Precision@k, Recall@k, MAP
- Appliquer le feedback de pertinence (Rocchio)
- Étudier l'impact du prétraitement (ablation)

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🚀 Utilisation

### Configuration Git

```bash
# Cloner le dépôt (si applicable)
git clone <repo-url>

# Ajouter tous les fichiers
git add .

# Premier commit
git commit -m "Initial commit"

# Créer une branche
git checkout -b develop
```

### Exécution complète du projet

```bash
python main_experiment.py
```

Cette commande exécute automatiquement:
1. Construction de l'index inversé
2. Création de 4 modèles TF-IDF avec différentes configurations
3. Exécution de 8 requêtes biomédicales
4. Évaluation avec métriques IR (P@5, P@10, R@10, AP, MAP)
5. Application du feedback Rocchio
6. Étude d'ablation comparative
7. Génération des visualisations et du rapport d'analyse

### Utilisation du système individuellement

```python
from pubmed_ir_system import BiomedicalIRSystem

# Créer le système
system = BiomedicalIRSystem(use_stopwords=True, use_stemming=False, min_df=3)

# Charger les données
system.load_data('pubmed_open.csv')

# Construire le modèle TF-IDF
system.build_tfidf_model()

# Exécuter une requête
results = system.rank_query("breast cancer therapy", k=10)

# Afficher les résultats
for i, doc in enumerate(results, 1):
    print(f"{i}. Doc {doc['doc_id']} (score: {doc['score']:.4f})")
    print(f"   {doc['title']}")
```

## 📊 Requêtes Testées

1. breast cancer therapy
2. covid vaccine
3. gene mutation
4. antibiotic resistance
5. diabetes treatment
6. cardiovascular risk
7. neurodegenerative disease
8. medical imaging

## 🔬 Configurations Testées (Ablation)

| Configuration | Stopwords | Stemming | min_df |
|--------------|-----------|----------|--------|
| Baseline | ✓ | ✗ | 1 |
| No Stopwords | ✗ | ✗ | 1 |
| With Stemming | ✓ | ✓ | 1 |
| Full Pipeline | ✓ | ✓ | 2 |

## 📁 Fichiers Générés

- `inverted_index.json` - Index inversé {terme: {doc_id: tf}}
- `evaluation_results.csv` - Résultats d'évaluation détaillés
- `rocchio_results.csv` - Impact du feedback Rocchio
- `map_comparison.png` - Comparaison MAP entre configurations
- `rocchio_effect.png` - Effet du feedback sur P@10
- `metrics_by_query.png` - Métriques par requête
- `analyse_rapport.md` - Rapport d'analyse complet (10 questions)

## 📈 Métriques d'Évaluation

- **Precision@k**: Proportion de documents pertinents dans les k premiers résultats
- **Recall@k**: Proportion de documents pertinents retrouvés parmi tous les pertinents
- **Average Precision (AP)**: Moyenne des précisions à chaque document pertinent
- **Mean Average Precision (MAP)**: Moyenne des AP sur toutes les requêtes

## 🔄 Feedback de Pertinence (Rocchio)

Formule: `q' = α·q + β·(1/|D+|)·Σ(d∈D+) - γ·(1/|D-|)·Σ(d∈D-)`

Paramètres par défaut:
- α = 1.0 (poids requête originale)
- β = 0.75 (poids documents pertinents)
- γ = 0.15 (poids documents non pertinents)

## 📝 Structure du Projet

```
.
├── .gitignore                   # Fichiers ignorés par Git
├── pubmed_ir_system.py          # Classes principales du système
├── main_experiment.py           # Script d'exécution des expériences
├── test_system.py               # Tests unitaires
├── requirements.txt             # Dépendances Python
├── pubmed_open.csv              # Dataset (généré si absent)
├── README.md                    # Ce fichier
├── GUIDE_DEMARRAGE.md           # Guide de démarrage
├── QUICK_REFERENCE.md           # Référence rapide
├── PRESENTATION.md              # Présentation du projet
├── PROJET_COMPLET.md            # Documentation complète
└── [fichiers générés]           # Résultats et visualisations
```

## 🎓 Auteur

Projet réalisé dans le cadre du cours "Techniques d'Indexation et de Référencement" - ISAMM

## 📄 Licence

Projet académique - Usage éducatif uniquement
