#!/usr/bin/env python3
"""
Script de test pour diagnostiquer le problème de sérialisation
"""

from run import app
from app.model import ReactionAllergique, Utilisateur, Aliment

def test_to_dict():
    """Tester la méthode to_dict() directement"""
    with app.app_context():
        print("🔍 Test de la méthode to_dict()")
        
        # Récupérer une réaction existante
        reaction = ReactionAllergique.query.first()
        
        if not reaction:
            print("❌ Aucune réaction trouvée")
            return
        
        print(f"✅ Réaction trouvée: ID {reaction.id}")
        print(f"   - Utilisateur ID: {reaction.utilisateur_id}")
        print(f"   - Aliment ID: {reaction.aliment_id}")
        print(f"   - Times eaten: {reaction.times_eaten}")
        print(f"   - Times reacted: {reaction.times_reacted}")
        
        try:
            print("\n🧪 Test de to_dict()...")
            result = reaction.to_dict()
            print(f"✅ to_dict() réussi: {result}")
            
            print("\n🧪 Test des méthodes individuelles...")
            print(f"   - probabilite_allergie(): {reaction.probabilite_allergie()}")
            print(f"   - is_allergic(): {reaction.is_allergic()}")
            
        except Exception as e:
            print(f"❌ Erreur to_dict(): {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    test_to_dict()
