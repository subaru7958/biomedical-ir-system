# Guide de Démarrage Rapide

## 🚀 Installation en 3 étapes

### 1. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2. Exécuter le projet complet

```bash
python main_experiment.py
```

Cette commande va:
- ✅ Créer un dataset d'exemple (si pubmed_open.csv n'existe pas)
- ✅ Construire l'index inversé
- ✅ Créer 4 modèles TF-IDF différents
- ✅ Exécuter 8 requêtes biomédicales
- ✅ Calculer toutes les métriques (P@5, P@10, R@10, AP, MAP)
- ✅ Appliquer le feedback Rocchio
- ✅ Générer les graphiques et le rapport d'analyse

**Temps d'exécution**: ~30 secondes

### 3. Consulter les résultats

Fichiers générés:
- `inverted_index.json` - Index inversé complet
- `evaluation_results.csv` - Métriques détaillées
- `rocchio_results.csv` - Impact du feedback
- `map_comparison.png` - Graphique comparatif
- `rocchio_effect.png` - Effet du feedback
- `metrics_by_query.png` - Métriques par requête
- `analyse_rapport.md` - Rapport complet (10 questions)

---

## 📓 Alternative: Jupyter Notebook

Pour une exploration interactive:

```bash
jupyter notebook biomedical_ir_notebook.ipynb
```

Le notebook contient:
- Cellules exécutables pas à pas
- Visualisations interactives
- Explications détaillées
- Possibilité de modifier les paramètres

---

## 🔧 Utilisation Personnalisée

### Utiliser votre propre dataset

Remplacez `pubmed_open.csv` par votre fichier avec les colonnes:
- `title` - Titre de l'article
- `abstract` - Résumé
- `mesh` (optionnel) - Termes MeSH

```python
from pubmed_ir_system import BiomedicalIRSystem

# Créer le système
system = BiomedicalIRSystem(
    use_stopwords=True,   # Utiliser les stopwords
    use_stemming=False,   # Pas de stemming
    min_df=3              # Fréquence minimale
)

# Charger vos données
system.load_data('votre_fichier.csv')

# Construire le modèle
system.build_tfidf_model()

# Rechercher
results = system.rank_query("votre requête", k=10)

# Afficher
for doc in results:
    print(f"Doc {doc['doc_id']}: {doc['score']:.4f}")
    print(f"  {doc['title']}")
```

### Tester différentes configurations

```python
# Configuration 1: Baseline
sys1 = BiomedicalIRSystem(use_stopwords=True, use_stemming=False, min_df=1)

# Configuration 2: Avec stemming
sys2 = BiomedicalIRSystem(use_stopwords=True, use_stemming=True, min_df=1)

# Configuration 3: Sans stopwords
sys3 = BiomedicalIRSystem(use_stopwords=False, use_stemming=False, min_df=1)

# Configuration 4: Pipeline complet
sys4 = BiomedicalIRSystem(use_stopwords=True, use_stemming=True, min_df=2)
```

### Appliquer Rocchio

```python
# Documents pertinents et non pertinents
relevant_docs = [0, 1, 2]
non_relevant_docs = [7, 8, 9]

# Appliquer le feedback
new_sims = system.rocchio_feedback(
    query="breast cancer therapy",
    relevant_docs=relevant_docs,
    non_relevant_docs=non_relevant_docs,
    alpha=1.0,   # Poids requête originale
    beta=0.75,   # Poids documents pertinents
    gamma=0.15   # Poids documents non pertinents
)

# Récupérer les nouveaux résultats
new_top = np.argsort(new_sims)[::-1][:10]
```

---

## 📊 Comprendre les Métriques

### Precision@k
Proportion de documents pertinents dans les k premiers résultats.
- **P@5 = 0.8** → 4 documents pertinents sur les 5 premiers
- **P@10 = 0.6** → 6 documents pertinents sur les 10 premiers

### Recall@k
Proportion de tous les documents pertinents retrouvés dans les k premiers.
- **R@10 = 0.75** → 75% des documents pertinents sont dans le top 10

### Average Precision (AP)
Moyenne des précisions à chaque position où un document pertinent apparaît.
- Favorise les systèmes qui placent les documents pertinents en haut

### Mean Average Precision (MAP)
Moyenne des AP sur toutes les requêtes.
- **Métrique principale** pour comparer les systèmes

---

## ❓ FAQ

### Q: Le script ne trouve pas pubmed_open.csv
**R**: Le script crée automatiquement un dataset d'exemple. Pour utiliser vos données, créez un CSV avec les colonnes `title`, `abstract`, `mesh`.

### Q: Comment ajouter plus de requêtes?
**R**: Modifiez la liste `QUERIES` dans `main_experiment.py`:
```python
QUERIES = [
    "breast cancer therapy",
    "covid vaccine",
    # Ajoutez vos requêtes ici
    "ma nouvelle requête",
]
```

### Q: Comment changer les paramètres de Rocchio?
**R**: Dans la fonction `rocchio_feedback()`, modifiez:
```python
system.rocchio_feedback(
    query, 
    relevant_docs, 
    non_relevant_docs,
    alpha=1.0,   # Augmenter pour plus de poids à la requête originale
    beta=0.75,   # Augmenter pour plus de poids aux docs pertinents
    gamma=0.15   # Augmenter pour plus de pénalité aux docs non pertinents
)
```

### Q: Comment améliorer les performances?
**R**: Essayez:
1. Ajuster `min_df` (2-5 pour corpus moyens)
2. Activer le stemming pour normaliser les termes
3. Utiliser un dictionnaire de synonymes médicaux
4. Pondérer différemment title vs abstract
5. Utiliser des embeddings (Word2Vec, BERT médical)

---

## 📚 Ressources

- **scikit-learn TF-IDF**: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- **NLTK**: https://www.nltk.org/
- **PubMed**: https://pubmed.ncbi.nlm.nih.gov/
- **MeSH Terms**: https://www.ncbi.nlm.nih.gov/mesh

---

## 🆘 Support

En cas de problème:
1. Vérifiez que toutes les dépendances sont installées
2. Assurez-vous d'utiliser Python 3.7+
3. Consultez les messages d'erreur dans la console
4. Vérifiez le format de votre CSV

---

**Bon courage avec votre projet! 🎓**
