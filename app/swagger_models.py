"""
Modèles Swagger optimisés pour la documentation API
Descriptions détaillées et exemples réalistes pour l'interface utilisateur
"""

from flask_restx import fields

def create_allergy_swagger_models(api):
    """Créer les modèles Swagger spécifiques aux allergies avec descriptions détaillées"""
    
    # Modèle de profil allergique complet
    allergy_profile = api.model('AllergyProfile', {
        'utilisateur': fields.Raw(description='Informations utilisateur', example={
            'id': 2,
            'nom_complet': 'Marie Martin',
            'email': 'marie.martin@example.com'
        }),
        'resume_allergique': fields.Raw(description='Résumé statistique des allergies', example={
            'total_aliments_testes': 5,
            'allergies_detectees': 2,
            'pourcentage_allergies': 40.0,
            'niveau_risque_global': 'PROFIL À HAUT RISQUE'
        }),
        'allergies_confirmees': fields.List(fields.Raw, description='Liste des allergies confirmées', example=[
            {
                'allergie': {'nom': 'Intolérance au lactose', 'gravite': 'Modéré'},
                'detectee_automatiquement': True,
                'gravite_personnelle': 'Modérée'
            }
        ]),
        'analyse_risques_aliments': fields.List(fields.Raw, description='Analyse de risque par aliment', example=[
            {
                'aliment': {'nom': 'Lait', 'id': 16},
                'times_eaten': 13,
                'times_reacted': 4,
                'probabilite_allergie': 30.77,
                'niveau_risque': 'TRÈS ÉLEVÉ',
                'is_allergic': True
            }
        ]),
        'recommandations': fields.List(fields.Raw, description='Recommandations personnalisées', example=[
            {
                'type': 'ÉVITEMENT',
                'priorite': 'HAUTE',
                'message': 'Évitez les 2 aliment(s) à risque identifié(s)'
            }
        ])
    })

    # Modèle de vérification de risque en temps réel
    risk_check = api.model('RiskCheck', {
        'utilisateur': fields.Raw(description='Informations utilisateur', example={
            'id': 3,
            'nom_complet': 'Pierre Durand'
        }),
        'aliment': fields.Raw(description='Informations aliment', example={
            'id': 7,
            'nom': 'Lait de vache'
        }),
        'analyse_risque': fields.Raw(description='Analyse détaillée du risque', example={
            'niveau_risque': 'TRÈS ÉLEVÉ',
            'probabilite_allergie': 40.0,
            'recommandation': 'ÉVITEMENT FORTEMENT RECOMMANDÉ',
            'allergie_confirmee': False,
            'historique_reactions': {
                'times_eaten': 15,
                'times_reacted': 6
            }
        }),
        'timestamp': fields.String(description='Horodatage de l\'analyse', example='2025-06-13T21:30:00.123456')
    })

    # Modèle de statistiques globales
    global_statistics = api.model('GlobalStatistics', {
        'resume_global': fields.Raw(description='Statistiques générales du système', example={
            'total_utilisateurs': 4,
            'total_reactions_enregistrees': 17,
            'total_allergies_confirmees': 4,
            'detections_automatiques_30j': 4,
            'taux_detection_auto': 100.0
        }),
        'allergies_plus_frequentes': fields.List(fields.Raw, description='Top des allergies les plus courantes', example=[
            {'allergie': 'Intolérance au lactose', 'nombre_cas': 2},
            {'allergie': 'Allergie à Lait de vache', 'nombre_cas': 1}
        ]),
        'aliments_plus_problematiques': fields.List(fields.Raw, description='Aliments avec le plus haut taux de réaction', example=[
            {'aliment': 'Arachides', 'taux_reaction_moyen': 50.0},
            {'aliment': 'Lait de vache', 'taux_reaction_moyen': 40.0}
        ]),
        'timestamp': fields.String(description='Horodatage des statistiques', example='2025-06-13T21:30:00.123456')
    })

    # Modèle d'entrée pour enregistrer une réaction
    reaction_input = api.model('ReactionInput', {
        'aliment_id': fields.Integer(description='ID de l\'aliment concerné (optionnel si recette_id fourni)', example=7),
        'recette_id': fields.Integer(description='ID de la recette concernée (optionnel si aliment_id fourni)', example=None),
        'times_eaten': fields.Integer(required=True, description='Nombre total de fois où l\'aliment/recette a été consommé', example=15, min=1),
        'times_reacted': fields.Integer(required=True, description='Nombre de fois où une réaction allergique s\'est produite', example=6, min=0)
    })

    # Modèle de réponse après enregistrement de réaction
    reaction_response = api.model('ReactionResponse', {
        'id': fields.Integer(description='ID unique de la réaction enregistrée', example=12),
        'utilisateur_id': fields.Integer(description='ID de l\'utilisateur', example=3),
        'aliment_id': fields.Integer(description='ID de l\'aliment', example=7),
        'times_eaten': fields.Integer(description='Nombre de consommations', example=15),
        'times_reacted': fields.Integer(description='Nombre de réactions', example=6),
        'probabilite_allergie': fields.Float(description='Probabilité d\'allergie calculée (%)', example=40.0),
        'is_allergic': fields.Boolean(description='True si probabilité > 30%', example=True),
        'allergie_detectee_automatiquement': fields.Boolean(description='True si une allergie a été automatiquement ajoutée au profil', example=True),
        'updated_at': fields.String(description='Date de dernière mise à jour', example='2025-06-13T21:30:00.123456')
    })

    # Modèle de liste des allergies d'un utilisateur
    user_allergies = api.model('UserAllergies', {
        'utilisateur': fields.Raw(description='Informations utilisateur', example={
            'id': 3,
            'nom': 'Durand',
            'prenom': 'Pierre',
            'email': 'pierre.durand@example.com'
        }),
        'total_allergies': fields.Integer(description='Nombre total d\'allergies confirmées', example=2),
        'allergies_auto_detectees': fields.Integer(description='Nombre d\'allergies détectées automatiquement par l\'IA', example=2),
        'allergies': fields.List(fields.Raw, description='Liste détaillée des allergies', example=[
            {
                'id': 1,
                'nom': 'Allergie à Lait de vache',
                'description': 'Allergie détectée automatiquement',
                'gravite': 'Modéré',
                'gravite_personnelle': 'Modérée',
                'detectee_automatiquement': True,
                'date_detection': '2025-06-13T21:20:46.220000'
            }
        ])
    })

    return {
        'allergy_profile': allergy_profile,
        'risk_check': risk_check,
        'global_statistics': global_statistics,
        'reaction_input': reaction_input,
        'reaction_response': reaction_response,
        'user_allergies': user_allergies
    }

def create_general_swagger_models(api):
    """Créer les modèles Swagger généraux avec descriptions améliorées"""
    
    # Modèle d'erreur standard
    error_model = api.model('Error', {
        'message': fields.String(description='Message d\'erreur descriptif', example='Utilisateur non trouvé'),
        'error': fields.String(description='Type d\'erreur technique', example='NotFound'),
        'status_code': fields.Integer(description='Code de statut HTTP', example=404)
    })

    # Modèle de succès standard
    success_model = api.model('Success', {
        'message': fields.String(description='Message de confirmation', example='Opération réussie'),
        'success': fields.Boolean(description='Statut de l\'opération', example=True),
        'id': fields.Integer(description='ID de l\'élément créé/modifié (optionnel)', example=123)
    })

    # Modèle d'aliment détaillé
    aliment_model = api.model('Aliment', {
        'id': fields.Integer(description='Identifiant unique de l\'aliment', example=16),
        'nom': fields.String(description='Nom de l\'aliment', example='Lait de vache'),
        'description': fields.String(description='Description détaillée', example='Lait entier de vache, source de calcium et protéines'),
        'calories': fields.Float(description='Calories pour 100g', example=61.0),
        'proteines': fields.Float(description='Protéines en grammes pour 100g', example=3.4),
        'lipides': fields.Float(description='Lipides en grammes pour 100g', example=3.2),
        'glucides': fields.Float(description='Glucides en grammes pour 100g', example=4.7),
        'fibres': fields.Float(description='Fibres en grammes pour 100g', example=0.0),
        'type_aliment': fields.String(description='Catégorie d\'aliment', example='Produit laitier'),
        'categorie_id': fields.Integer(description='ID de la catégorie', example=2),
        'created_at': fields.String(description='Date de création', example='2025-06-13T21:20:46.220000')
    })

    # Modèle d'utilisateur détaillé
    utilisateur_model = api.model('Utilisateur', {
        'id': fields.Integer(description='Identifiant unique de l\'utilisateur', example=3),
        'nom': fields.String(description='Nom de famille', example='Durand'),
        'prenom': fields.String(description='Prénom', example='Pierre'),
        'email': fields.String(description='Adresse email', example='pierre.durand@example.com'),
        'age': fields.Integer(description='Âge en années', example=35),
        'poids': fields.Float(description='Poids en kilogrammes', example=75.5),
        'taille': fields.Float(description='Taille en centimètres', example=178.0),
        'created_at': fields.String(description='Date de création du compte', example='2025-06-13T21:20:46.220000')
    })

    return {
        'error': error_model,
        'success': success_model,
        'aliment': aliment_model,
        'utilisateur': utilisateur_model
    }
