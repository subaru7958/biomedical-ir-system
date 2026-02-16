"""
Mini-projet 4 — Système de Recherche d'Information Biomédicale
Biomedical Information Retrieval System
"""

import json
import numpy as np
import pandas as pd
from collections import defaultdict
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords
import nltk
import matplotlib.pyplot as plt

# Download required NLTK data
try:
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt', quiet=True)
except:
    pass


class InvertedIndex:
    """Classe pour construire et gérer l'index inversé"""
    
    def __init__(self):
        self.index = defaultdict(dict)
        self.doc_count = 0
    
    def build(self, documents):
        """Construit l'index inversé {terme: {doc_id: tf}}"""
        self.doc_count = len(documents)
        
        for doc_id, doc in enumerate(documents):
            # Tokenisation simple
            terms = doc.lower().split()
            term_freq = defaultdict(int)
            
            # Compter les fréquences
            for term in terms:
                term_freq[term] += 1
            
            # Ajouter à l'index
            for term, freq in term_freq.items():
                self.index[term][doc_id] = freq
        
        return self.index
    
    def save(self, filepath='inverted_index.json'):
        """Sauvegarde l'index en JSON"""
        # Convertir les clés int en str pour JSON
        json_index = {
            term: {str(doc_id): tf for doc_id, tf in docs.items()}
            for term, docs in self.index.items()
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(json_index, f, indent=2)
        
        print(f"✓ Index sauvegardé: {filepath}")
        print(f"  Termes uniques: {len(self.index)}")
        print(f"  Documents: {self.doc_count}")
    
    def load(self, filepath='inverted_index.json'):
        """Charge l'index depuis JSON"""
        with open(filepath, 'r', encoding='utf-8') as f:
            json_index = json.load(f)
        
        self.index = {
            term: {int(doc_id): tf for doc_id, tf in docs.items()}
            for term, docs in json_index.items()
        }
        return self.index


class BiomedicalIRSystem:
    """Système de recherche d'information biomédicale"""
    
    def __init__(self, use_stopwords=True, use_stemming=False, min_df=3):
        self.use_stopwords = use_stopwords
        self.use_stemming = use_stemming
        self.min_df = min_df
        self.vectorizer = None
        self.X = None
        self.docs = None
        self.df = None
        self.stemmer = PorterStemmer() if use_stemming else None
        
    def preprocess_text(self, text):
        """Prétraitement optionnel avec stemming"""
        if self.use_stemming and self.stemmer:
            tokens = text.lower().split()
            return ' '.join([self.stemmer.stem(token) for token in tokens])
        return text
    
    def load_data(self, filepath='pubmed_open.csv'):
        """Charge les données PubMed"""
        self.df = pd.read_csv(filepath)
        self.docs = (
            self.df['title'].fillna('') + '. ' + 
            self.df['abstract'].fillna('')
        ).tolist()
        
        # Appliquer le prétraitement
        if self.use_stemming:
            self.docs = [self.preprocess_text(doc) for doc in self.docs]
        
        print(f"✓ Chargé {len(self.docs)} documents")
        return self.docs
    
    def build_tfidf_model(self):
        """Construit le modèle TF-IDF"""
        stop_words = 'english' if self.use_stopwords else None
        
        self.vectorizer = TfidfVectorizer(
            stop_words=stop_words,
            min_df=self.min_df,
            max_df=0.8
        )
        
        self.X = self.vectorizer.fit_transform(self.docs)
        
        print(f"✓ Modèle TF-IDF construit")
        print(f"  Vocabulaire: {len(self.vectorizer.vocabulary_)} termes")
        print(f"  Matrice: {self.X.shape}")
        
        return self.X
    
    def rank_query(self, query, k=10):
        """Classe les documents par similarité cosinus"""
        query_processed = self.preprocess_text(query) if self.use_stemming else query
        qv = self.vectorizer.transform([query_processed])
        sims = cosine_similarity(qv, self.X).ravel()
        top_indices = np.argsort(sims)[::-1][:k]
        
        results = []
        for idx in top_indices:
            results.append({
                'doc_id': int(idx),
                'score': float(sims[idx]),
                'title': self.df.iloc[idx]['title'] if 'title' in self.df.columns else '',
                'abstract': self.df.iloc[idx]['abstract'][:200] if 'abstract' in self.df.columns else ''
            })
        
        return results
    
    def rocchio_feedback(self, query, relevant_docs, non_relevant_docs, 
                         alpha=1.0, beta=0.75, gamma=0.15):
        """Applique l'algorithme de Rocchio pour le feedback de pertinence"""
        query_processed = self.preprocess_text(query) if self.use_stemming else query
        q_vec = self.vectorizer.transform([query_processed]).toarray()
        
        # Vecteurs des documents pertinents et non pertinents
        if len(relevant_docs) > 0:
            Dpos = self.X[relevant_docs].toarray()
        else:
            Dpos = np.array([])
        
        if len(non_relevant_docs) > 0:
            Dneg = self.X[non_relevant_docs].toarray()
        else:
            Dneg = np.array([])
        
        # Formule de Rocchio
        qp = alpha * q_vec
        
        if Dpos.shape[0] > 0:
            qp = qp + beta * Dpos.mean(axis=0)
        
        if Dneg.shape[0] > 0:
            qp = qp - gamma * Dneg.mean(axis=0)
        
        # Calculer les similarités avec la nouvelle requête
        sims = cosine_similarity(qp, self.X).ravel()
        
        return sims
    
    def check_relevance(self, doc_id, query_terms):
        """Vérifie la pertinence d'un document (proxy basé sur les termes)"""
        doc_text = self.docs[doc_id].lower()
        
        # Compter combien de termes de la requête apparaissent
        query_tokens = query_terms.lower().split()
        matches = sum(1 for term in query_tokens if term in doc_text)
        
        # Pertinent si au moins 50% des termes sont présents
        return matches >= len(query_tokens) * 0.5


class IREvaluator:
    """Classe pour évaluer les performances du système IR"""
    
    @staticmethod
    def precision_at_k(relevant, retrieved, k):
        """Calcule Precision@k"""
        retrieved_k = retrieved[:k]
        relevant_retrieved = len(set(relevant) & set(retrieved_k))
        return relevant_retrieved / k if k > 0 else 0
    
    @staticmethod
    def recall_at_k(relevant, retrieved, k):
        """Calcule Recall@k"""
        retrieved_k = retrieved[:k]
        relevant_retrieved = len(set(relevant) & set(retrieved_k))
        return relevant_retrieved / len(relevant) if len(relevant) > 0 else 0
    
    @staticmethod
    def average_precision(relevant, retrieved):
        """Calcule Average Precision (AP)"""
        if len(relevant) == 0:
            return 0.0
        
        score = 0.0
        num_relevant = 0
        
        for i, doc_id in enumerate(retrieved):
            if doc_id in relevant:
                num_relevant += 1
                precision = num_relevant / (i + 1)
                score += precision
        
        return score / len(relevant)
    
    @staticmethod
    def mean_average_precision(queries_results):
        """Calcule Mean Average Precision (MAP)"""
        aps = [IREvaluator.average_precision(rel, ret) 
               for rel, ret in queries_results]
        return np.mean(aps) if aps else 0.0


def create_sample_dataset():
    """Crée un dataset d'exemple si pubmed_open.csv n'existe pas"""
    sample_data = {
        'title': [
            'Breast cancer therapy with targeted agents',
            'COVID-19 vaccine efficacy and safety',
            'Gene mutation in hereditary diseases',
            'Antibiotic resistance mechanisms in bacteria',
            'Diabetes treatment and management strategies',
            'Cardiovascular risk factors in elderly patients',
            'Neurodegenerative disease progression markers',
            'Medical imaging techniques for cancer detection',
            'Immunotherapy for breast cancer patients',
            'SARS-CoV-2 vaccine development timeline',
        ],
        'abstract': [
            'This study examines targeted therapy approaches for breast cancer treatment including HER2 inhibitors and hormone therapy.',
            'Analysis of COVID-19 vaccine trials showing high efficacy rates and acceptable safety profiles in diverse populations.',
            'Investigation of genetic mutations associated with hereditary cancer syndromes and their clinical implications.',
            'Mechanisms of antibiotic resistance in pathogenic bacteria and strategies to combat resistance.',
            'Comprehensive review of diabetes management including insulin therapy, oral medications, and lifestyle interventions.',
            'Study of cardiovascular disease risk factors including hypertension, cholesterol, and diabetes in aging populations.',
            'Biomarkers for early detection and monitoring of Alzheimer disease and Parkinson disease progression.',
            'Comparison of imaging modalities including MRI, CT, and PET scans for tumor detection and staging.',
            'Clinical trial results for immunotherapy combinations in metastatic breast cancer treatment.',
            'Development and testing of mRNA vaccines against SARS-CoV-2 coronavirus pandemic.',
        ],
        'mesh': [
            'Breast Neoplasms; Drug Therapy',
            'COVID-19 Vaccines; Immunization',
            'Mutation; Genetic Diseases',
            'Drug Resistance, Bacterial; Antibiotics',
            'Diabetes Mellitus; Therapeutics',
            'Cardiovascular Diseases; Risk Factors',
            'Neurodegenerative Diseases; Biomarkers',
            'Diagnostic Imaging; Neoplasms',
            'Breast Neoplasms; Immunotherapy',
            'COVID-19; Vaccines',
        ]
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv('pubmed_open.csv', index=False)
    print("✓ Dataset d'exemple créé: pubmed_open.csv")
    return df


if __name__ == "__main__":
    print("=" * 60)
    print("Système de Recherche d'Information Biomédicale")
    print("=" * 60)
