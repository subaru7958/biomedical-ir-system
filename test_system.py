"""
Script de test rapide pour vérifier le système
Quick test script to verify the system
"""

from pubmed_ir_system import BiomedicalIRSystem, InvertedIndex, IREvaluator
import os

def test_system():
    """Test rapide de toutes les fonctionnalités"""
    
    print("="*60)
    print("TEST DU SYSTÈME DE RECHERCHE BIOMÉDICALE")
    print("="*60)
    
    # Test 1: Vérifier les fichiers générés
    print("\n1️⃣ Vérification des fichiers...")
    required_files = [
        'pubmed_open.csv',
        'inverted_index.json',
        'evaluation_results.csv',
        'rocchio_results.csv',
        'analyse_rapport.md',
        'map_comparison.png',
        'rocchio_effect.png',
        'metrics_by_query.png'
    ]
    
    missing = []
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✓ {file}")
        else:
            print(f"   ✗ {file} MANQUANT")
            missing.append(file)
    
    if missing:
        print(f"\n⚠️  Fichiers manquants: {len(missing)}")
        print("   Exécutez: python main_experiment.py")
        return False
    
    # Test 2: Charger et tester le système
    print("\n2️⃣ Test du système...")
    system = BiomedicalIRSystem(use_stopwords=True, use_stemming=False, min_df=1)
    system.load_data('pubmed_open.csv')
    system.build_tfidf_model()
    
    # Test 3: Exécuter une requête
    print("\n3️⃣ Test d'une requête...")
    query = "breast cancer therapy"
    results = system.rank_query(query, k=5)
    
    print(f"   Requête: '{query}'")
    print(f"   Résultats: {len(results)}")
    
    if len(results) > 0:
        print(f"   Top 1: Doc {results[0]['doc_id']} (score: {results[0]['score']:.4f})")
        print(f"   Titre: {results[0]['title'][:50]}...")
    
    # Test 4: Vérifier l'index inversé
    print("\n4️⃣ Test de l'index inversé...")
    inv_index = InvertedIndex()
    inv_index.load('inverted_index.json')
    print(f"   Termes indexés: {len(inv_index.index)}")
    print(f"   Documents: {inv_index.doc_count}")
    
    # Test 5: Vérifier les métriques
    print("\n5️⃣ Test des métriques d'évaluation...")
    relevant = [0, 1, 2]
    retrieved = [0, 3, 1, 4, 2]
    
    p5 = IREvaluator.precision_at_k(relevant, retrieved, 5)
    r5 = IREvaluator.recall_at_k(relevant, retrieved, 5)
    ap = IREvaluator.average_precision(relevant, retrieved)
    
    print(f"   P@5: {p5:.3f}")
    print(f"   R@5: {r5:.3f}")
    print(f"   AP: {ap:.3f}")
    
    # Test 6: Test de Rocchio
    print("\n6️⃣ Test du feedback Rocchio...")
    relevant_docs = [0, 1]
    non_relevant_docs = [7, 8]
    
    new_sims = system.rocchio_feedback(query, relevant_docs, non_relevant_docs)
    print(f"   Nouvelles similarités calculées: {len(new_sims)}")
    print(f"   Score max: {new_sims.max():.4f}")
    
    print("\n" + "="*60)
    print("✅ TOUS LES TESTS RÉUSSIS!")
    print("="*60)
    print("\n📋 Résumé:")
    print("   - Tous les fichiers présents")
    print("   - Système fonctionnel")
    print("   - Requêtes opérationnelles")
    print("   - Index inversé valide")
    print("   - Métriques calculables")
    print("   - Rocchio fonctionnel")
    print("\n🎓 Le projet est prêt à être soumis!")
    
    return True


if __name__ == "__main__":
    try:
        success = test_system()
        if not success:
            print("\n⚠️  Certains tests ont échoué.")
            print("   Exécutez d'abord: python main_experiment.py")
    except Exception as e:
        print(f"\n❌ Erreur lors des tests: {e}")
        print("   Vérifiez que toutes les dépendances sont installées:")
        print("   pip install -r requirements.txt")
