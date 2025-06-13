from flask import Flask
from flask_migrate import Migrate
from flask_restx import Api
from app.db.db import db
from app.initialize_functions import register_blueprints
import os

def create_app():
    """Factory function principale avec API Flask-RESTX"""
    app = Flask(__name__)
    app.url_map.strict_slashes = False

    # 🔧 DEBUG: Afficher les variables d'environnement importantes
    print(f"🔍 DATABASE_URL trouvée: {os.environ.get('DATABASE_URL', 'NON TROUVÉE')}")
    print(f"🔍 FLASK_ENV: {os.environ.get('FLASK_ENV', 'NON DÉFINIE')}")
    
    app.config.from_object("app.config.config.Config")
    
    # 🔧 DEBUG: Vérifier la config après chargement
    print(f"🔍 SQLALCHEMY_DATABASE_URI utilisée: {app.config.get('SQLALCHEMY_DATABASE_URI', 'NON DÉFINIE')}")
    
    # Configuration Swagger/OpenAPI
    api = Api(
        app, 
        version='1.0', 
        title='Système Avancé de Gestion Alimentaire avec Intelligence Artificielle',
        description='''
        ## API REST pour la gestion intelligente des aliments et détection automatique d'allergies

        ### Fonctionnalité Principale - Intelligence Artificielle :
        - 🤖 **Détection automatique d'allergies** : Analyse des probabilités basée sur l'historique de consommation
        - 📊 **Calcul de risques en temps réel** : Évaluation instantanée du risque allergique utilisateur/aliment  
        - 💡 **Recommandations personnalisées** : Suggestions intelligentes d'évitement ou de consommation
        - 📈 **Analyse de tendances** : Statistiques globales et patterns allergiques
        - 🏥 **Classification automatique** : 5 niveaux de risque (AUCUN → TRÈS ÉLEVÉ)

        ### Seuil de Détection IA :
        Le système détecte automatiquement une allergie quand la probabilité de réaction dépasse 30% 
        (calculée via : nombre_réactions / nombre_consommations × 100)

        ### Autres Fonctionnalités :
        - 🥗 **Aliments** : Gestion complète des aliments et valeurs nutritionnelles
        - 🍳 **Recettes** : Création et gestion de recettes culinaires
        - 👤 **Utilisateurs** : Gestion des profils utilisateurs
        - 🍽️ **Menus & Planification** : Organisation de repas et événements

        ### Guide d'Utilisation :
        1. **Commencez par /allergies/statistics** pour voir les tendances globales
        2. **Testez /allergies/users/{id}/profile** pour analyser un profil allergique
        3. **Utilisez /allergies/check/{user_id}/{aliment_id}** pour une vérification en temps réel
        4. Explorez les autres endpoints pour les fonctionnalités complémentaires

        ### Support Technique :
        - Tous les endpoints retournent du JSON
        - Codes de statut HTTP standards (200, 201, 400, 404, 500)
        - Documentation interactive complète ci-dessous
        ''',
        doc='/swagger-ui/',
        contact='Équipe TP 222 Flask',
        license='MIT License',
        prefix='/api'
    )
    
    # Initialiser la base de données et les migrations
    db.init_app(app)
    Migrate(app, db)
    
    # Enregistrer les blueprints avec l'API
    register_blueprints(app, api)
    
    return app

# Créer l'instance de l'application
app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)