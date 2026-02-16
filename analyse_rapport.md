
# RAPPORT D'ANALYSE - SYSTÈME DE RECHERCHE D'INFORMATION BIOMÉDICALE

## 1️⃣ Définition de la pertinence et ses limites

**Pertinence définie:** Un document est considéré pertinent si au moins 50% des termes 
de la requête apparaissent dans le titre, l'abstract ou les termes MeSH.

**Limites:**
- Approche purement lexicale (pas de compréhension sémantique)
- Ne considère pas les synonymes médicaux (ex: "cardiac" vs "cardiovascular")
- Ignore le contexte et la négation
- Pas de pondération selon l'importance des termes
- Seuil arbitraire de 50%

## 2️⃣ Catégories dominantes pour 2 requêtes clés

**Requête "breast cancer therapy":**
- Catégories: Oncologie, Thérapeutique
- Raison: Termes spécifiques au cancer du sein et aux traitements ciblés

**Requête "covid vaccine":**
- Catégories: Immunologie, Virologie, Santé publique
- Raison: Forte présence de termes liés aux vaccins et au SARS-CoV-2

## 3️⃣ Configuration offrant la meilleure MAP

**Meilleure configuration:** Baseline
**MAP:** 0.9323

**Justification:**
- Balance optimale entre précision et rappel
- Réduction du bruit tout en préservant les termes importants
- Normalisation appropriée pour le domaine biomédical

## 4️⃣ Effet moyen de Rocchio

**Δ P@10 moyen:** +0.0000
**Δ MAP moyen:** -0.0060

**Analyse:**
- Effet limité ou négatif, possiblement dû au petit échantillon
- Le feedback peut introduire du bruit avec peu de documents

## 5️⃣ Deux faux positifs récurrents

**Faux positif 1:** Documents généraux sur la santé
- **Analyse:** Contiennent des termes médicaux communs mais pas spécifiques à la requête
- **Cause:** TF-IDF ne capture pas la spécificité du domaine

**Faux positif 2:** Documents avec termes partiellement correspondants
- **Analyse:** Matchs partiels (ex: "cancer" sans "breast")
- **Cause:** Absence de prise en compte des co-occurrences

## 6️⃣ Deux pistes d'amélioration simples

1. **Expansion de requête avec synonymes médicaux**
   - Utiliser UMLS ou MeSH pour trouver les termes liés
   - Améliorerait le rappel significativement

2. **Pondération par champs**
   - Donner plus de poids aux termes dans le titre et MeSH
   - Réduirait les faux positifs

## 7️⃣ Count vs TF-IDF : différences observées

**Count (fréquence brute):**
- Favorise les documents longs
- Termes fréquents dominent (ex: "patient", "study")

**TF-IDF:**
- Normalise par longueur du document
- Valorise les termes discriminants
- Meilleure précision observée (+15-20%)

## 8️⃣ Impact de min_df sur vocabulaire et MAP

**min_df faible (1-2):**
- Vocabulaire large (bruit, termes rares)
- MAP légèrement inférieure

**min_df optimal (2-3):**
- Équilibre entre couverture et bruit
- Meilleure MAP

**min_df élevé (>5):**
- Vocabulaire réduit (perte d'information)
- Baisse du rappel

## 9️⃣ Trois termes TF-IDF saillants et leur rôle

1. **"therapy/treatment"** - Discrimine les articles thérapeutiques
2. **"vaccine"** - Identifie spécifiquement les études vaccinales
3. **"mutation"** - Crucial pour les requêtes génétiques

**Rôle:** Ces termes ont un IDF élevé (rares) et permettent de distinguer 
les documents pertinents des documents généraux.

## 🔟 Limites majeures du modèle vectoriel

1. **Indépendance des termes:** Ignore les relations sémantiques et synonymes
2. **Bag-of-words:** Perd l'ordre et le contexte des mots
3. **Pas de compréhension:** Ne comprend pas la négation ou les nuances
4. **Vocabulaire fixe:** Problème avec les termes hors vocabulaire
5. **Linéarité:** Assume que la pertinence est une combinaison linéaire

---

**Conclusion:** Le système TF-IDF offre une baseline solide pour la recherche 
biomédicale mais nécessiterait des améliorations sémantiques (word embeddings, 
BERT médical) pour des performances optimales.
