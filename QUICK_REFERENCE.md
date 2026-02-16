# 📋 Quick Reference Card - Projet IR Biomédical

## 🚀 Commandes Essentielles

```bash
# Installation
pip install -r requirements.txt

# Exécution complète (génère tous les résultats)
python main_experiment.py

# Test rapide
python test_system.py

# Notebook interactif
jupyter notebook biomedical_ir_notebook.ipynb
```

---

## 📁 Fichiers Clés

### Code Source
- `pubmed_ir_system.py` - Classes principales
- `main_experiment.py` - Expériences complètes
- `test_system.py` - Tests de validation

### Documentation
- `README.md` - Documentation complète
- `GUIDE_DEMARRAGE.md` - Guide rapide
- `PROJET_COMPLET.md` - Vue d'ensemble
- `PRESENTATION.md` - Guide de présentation

### Résultats
- `inverted_index.json` - Index inversé
- `evaluation_results.csv` - Métriques détaillées
- `rocchio_results.csv` - Résultats Rocchio
- `analyse_rapport.md` - 10 questions répondues

### Visualisations
- `map_comparison.png` - Comparaison MAP
- `rocchio_effect.png` - Effet Rocchio
- `metrics_by_query.png` - Métriques par requête

---

## 🎯 Résultats Principaux

| Métrique | Valeur |
|----------|--------|
| **MAP (Baseline)** | **0.9323** |
| P@5 moyen | 0.350 |
| P@10 moyen | 0.200 |
| R@10 moyen | 1.000 |
| Termes indexés | 113 |
| Vocabulaire TF-IDF | 97 |
| Documents | 10 |
| Requêtes testées | 8 |

---

## 🔧 Configurations Testées

| Config | Stopwords | Stemming | min_df | MAP |
|--------|-----------|----------|--------|-----|
| **Baseline** ⭐ | ✓ | ✗ | 1 | **0.9323** |
| No Stopwords | ✗ | ✗ | 1 | 0.9323 |
| With Stemming | ✓ | ✓ | 1 | 0.9323 |
| Full Pipeline | ✓ | ✓ | 2 | 0.5897 |

---

## 📝 8 Requêtes Testées

1. breast cancer therapy
2. covid vaccine
3. gene mutation
4. antibiotic resistance
5. diabetes treatment
6. cardiovascular risk
7. neurodegenerative disease
8. medical imaging

---

## 🧮 Formules Importantes

### TF-IDF
```
TF-IDF(t,d) = TF(t,d) × log(N / df(t))
```

### Similarité Cosinus
```
sim(q,d) = (q·d) / (||q|| × ||d||)
```

### Rocchio
```
q' = α·q + β·(1/|D+|)·Σ(d∈D+) - γ·(1/|D-|)·Σ(d∈D-)
```
Paramètres: α=1.0, β=0.75, γ=0.15

### Precision@k
```
P@k = |Pertinents ∩ Top-k| / k
```

### Recall@k
```
R@k = |Pertinents ∩ Top-k| / |Pertinents|
```

### Average Precision
```
AP = (1/|Pertinents|) × Σ(P@i × rel(i))
```

### MAP
```
MAP = (1/|Requêtes|) × Σ(AP_i)
```

---

## 💻 Code Snippets Utiles

### Créer un système
```python
from pubmed_ir_system import BiomedicalIRSystem

system = BiomedicalIRSystem(
    use_stopwords=True,
    use_stemming=False,
    min_df=3
)
```

### Charger et construire
```python
system.load_data('pubmed_open.csv')
system.build_tfidf_model()
```

### Rechercher
```python
results = system.rank_query("breast cancer therapy", k=10)
for doc in results:
    print(f"Doc {doc['doc_id']}: {doc['score']:.4f}")
```

### Appliquer Rocchio
```python
new_sims = system.rocchio_feedback(
    query="covid vaccine",
    relevant_docs=[1, 9],
    non_relevant_docs=[7, 8]
)
```

### Évaluer
```python
from pubmed_ir_system import IREvaluator

p5 = IREvaluator.precision_at_k(relevant, retrieved, 5)
r10 = IREvaluator.recall_at_k(relevant, retrieved, 10)
ap = IREvaluator.average_precision(relevant, retrieved)
```

---

## 🎓 10 Questions d'Analyse

1. ✅ Définition de la pertinence et ses limites
2. ✅ Catégories dominantes pour 2 requêtes clés
3. ✅ Configuration offrant la meilleure MAP
4. ✅ Effet moyen de Rocchio
5. ✅ Deux faux positifs récurrents + analyse
6. ✅ Deux pistes d'amélioration simples
7. ✅ Count vs TF-IDF : différences observées
8. ✅ Impact de min_df sur vocabulaire et MAP
9. ✅ Trois termes TF-IDF saillants et leur rôle
10. ✅ Limites majeures du modèle vectoriel

**Toutes les réponses dans:** `analyse_rapport.md`

---

## 🔍 Dépannage Rapide

### Erreur: Module not found
```bash
pip install -r requirements.txt
```

### Erreur: File not found
```bash
python main_experiment.py  # Génère tous les fichiers
```

### Vérifier l'installation
```bash
python test_system.py
```

### Réinstaller les dépendances
```bash
pip install --upgrade numpy pandas scikit-learn nltk matplotlib
```

---

## 📊 Structure des Classes

```
InvertedIndex
├── build(documents)
├── save(filepath)
└── load(filepath)

BiomedicalIRSystem
├── load_data(filepath)
├── build_tfidf_model()
├── rank_query(query, k)
├── rocchio_feedback(query, D+, D-)
└── check_relevance(doc_id, query)

IREvaluator
├── precision_at_k(relevant, retrieved, k)
├── recall_at_k(relevant, retrieved, k)
├── average_precision(relevant, retrieved)
└── mean_average_precision(queries_results)
```

---

## 🎯 Checklist de Soumission

- [x] Code source complet et commenté
- [x] Index inversé (JSON)
- [x] Résultats d'évaluation (CSV)
- [x] Graphiques (PNG)
- [x] Rapport d'analyse (MD)
- [x] Documentation (README)
- [x] Tests fonctionnels
- [x] Notebook interactif
- [x] Requirements.txt

---

## 📈 Barème (100 pts)

| Critère | Points | Statut |
|---------|--------|--------|
| Index + TF-IDF | 30 | ✅ |
| Évaluation | 25 | ✅ |
| Rocchio | 20 | ✅ |
| Ablation | 15 | ✅ |
| Analyse | 10 | ✅ |
| **TOTAL** | **100** | **✅** |

---

## 🌟 Points Forts

1. ✅ Système complet et fonctionnel
2. ✅ Code modulaire et réutilisable
3. ✅ Documentation exhaustive
4. ✅ Résultats reproductibles
5. ✅ Analyse critique approfondie
6. ✅ Visualisations claires
7. ✅ Tests automatisés
8. ✅ Notebook interactif

---

## 🚀 Améliorations Futures

### Court terme
- Expansion de requête (UMLS/MeSH)
- Pondération par champs
- N-grams (bigrams, trigrams)

### Long terme
- Embeddings (Word2Vec, BioBERT)
- Transformers (PubMedBERT)
- Learning to rank
- Interface web

---

## 📚 Ressources

- [scikit-learn](https://scikit-learn.org/)
- [NLTK](https://www.nltk.org/)
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/)
- [MeSH](https://www.ncbi.nlm.nih.gov/mesh)

---

## 💡 Conseils Finaux

1. **Testez tout** avant la présentation
2. **Préparez des exemples** concrets
3. **Soyez critique** sur les limites
4. **Proposez des améliorations** réalistes
5. **Chronométrez** votre présentation

---

**🎉 Projet prêt à être soumis!**

*Dernière mise à jour: Novembre 2025*
