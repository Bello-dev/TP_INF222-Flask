#!/bin/bash

# 🚀 Script de Déploiement Automatique - TP_222_Flask
# Système Avancé de Gestion des Allergies avec IA

set -e  # Arrêt sur erreur

echo "============================================================"
echo "🎯 DÉPLOIEMENT SYSTÈME AVANCÉ DE GESTION DES ALLERGIES"
echo "============================================================"

# Couleurs pour les messages
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

function print_step() {
    echo -e "\n${BLUE}🔄 $1${NC}"
}

function print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

function print_warning() {
    echo -e "${YELLOW}⚠️ $1${NC}"
}

function print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Étape 1: Vérifier les prérequis
print_step "Vérification des prérequis..."

if ! command -v docker &> /dev/null; then
    print_error "Docker n'est pas installé"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose n'est pas installé"
    exit 1
fi

print_success "Docker et Docker Compose sont installés"

# Vérifier les ports
if lsof -Pi :5000 -sTCP:LISTEN -t >/dev/null 2>&1; then
    print_warning "Port 5000 déjà utilisé - arrêt du service existant..."
    sudo pkill -f ":5000" || true
fi

if lsof -Pi :5432 -sTCP:LISTEN -t >/dev/null 2>&1; then
    print_warning "Port 5432 déjà utilisé - vérification en cours..."
fi

# Étape 2: Nettoyer l'environnement précédent
print_step "Nettoyage de l'environnement précédent..."
docker-compose down -v 2>/dev/null || true
print_success "Environnement nettoyé"

# Étape 3: Construire et démarrer les conteneurs
print_step "Construction et démarrage des conteneurs..."
docker-compose up -d --build

print_success "Conteneurs démarrés"

# Étape 4: Attendre que la base de données soit prête
print_step "Attente de la disponibilité de la base de données..."
max_attempts=30
attempt=0

while [ $attempt -lt $max_attempts ]; do
    if docker-compose exec -T db pg_isready -U tp222_flask -d aliments_db >/dev/null 2>&1; then
        print_success "Base de données prête"
        break
    fi
    attempt=$((attempt + 1))
    echo -n "."
    sleep 2
done

if [ $attempt -eq $max_attempts ]; then
    print_error "Timeout - La base de données n'est pas prête"
    docker-compose logs db
    exit 1
fi

# Étape 5: Vérifier l'état des conteneurs
print_step "Vérification de l'état des conteneurs..."
docker-compose ps

# Étape 6: Initialiser la base de données
print_step "Initialisation de la base de données..."

# Vérifier si les migrations existent déjà
if docker-compose exec -T web test -d migrations; then
    print_warning "Dossier migrations existe déjà"
else
    print_step "Initialisation de Flask-Migrate..."
    docker-compose exec -T web flask db init
fi

print_step "Création des migrations..."
docker-compose exec -T web flask db migrate -m "Initial migration" || true

print_step "Application des migrations..."
docker-compose exec -T web flask db upgrade

print_success "Base de données initialisée"

# Étape 7: Peupler la base de données
print_step "Population de la base de données..."

print_step "Ajout des données de base (utilisateurs, catégories, aliments)..."
docker-compose exec -T web python seeder.py

print_step "Ajout des données d'allergies pour la démonstration IA..."
docker-compose exec -T web python populate_allergies_data.py

print_success "Base de données peuplée"

# Étape 8: Vérifier les données
print_step "Vérification des données insérées..."

# Vérification simple des tables
if docker-compose exec -T db psql -U tp222_flask -d aliments_db -c "\dt" >/dev/null 2>&1; then
    print_success "Tables créées avec succès"
    
    # Compter les utilisateurs (nom pluriel)
    USER_COUNT=$(docker-compose exec -T db psql -U tp222_flask -d aliments_db -c "SELECT COUNT(*) FROM utilisateurs;" | head -3 | tail -1 | tr -d ' ')
    echo "   • Utilisateurs: $USER_COUNT"
    
    # Compter les aliments (nom pluriel)
    ALIMENT_COUNT=$(docker-compose exec -T db psql -U tp222_flask -d aliments_db -c "SELECT COUNT(*) FROM aliments;" | head -3 | tail -1 | tr -d ' ')
    echo "   • Aliments: $ALIMENT_COUNT"
    
    # Compter les réactions allergiques
    REACTION_COUNT=$(docker-compose exec -T db psql -U tp222_flask -d aliments_db -c "SELECT COUNT(*) FROM reactions_allergiques;" | head -3 | tail -1 | tr -d ' ')
    echo "   • Réactions allergiques: $REACTION_COUNT"
    
    print_success "Données vérifiées avec succès"
else
    print_warning "Impossible de vérifier les données"
fi

# Étape 9: Tester l'API
print_step "Test de l'API..."
sleep 3

if curl -s -f http://localhost:5000/swagger-ui/ >/dev/null 2>&1; then
    print_success "API accessible"
else
    print_error "API non accessible - vérification des logs..."
    docker-compose logs web
    exit 1
fi

# Test des statistiques d'allergies
if curl -s -f http://localhost:5000/api/allergies/statistics >/dev/null 2>&1; then
    print_success "Endpoint des allergies fonctionnel"
else
    print_warning "Endpoint des allergies non accessible"
fi

# Étape 10: Afficher les informations de connexion
echo -e "\n============================================================"
echo -e "${GREEN}🎉 DÉPLOIEMENT RÉUSSI !${NC}"
echo "============================================================"
echo -e "🌐 Interface Swagger: ${BLUE}http://localhost:5000/swagger-ui/${NC}"
echo -e "🔗 API de base: ${BLUE}http://localhost:5000/api/${NC}"
echo -e "📊 Statistiques allergies: ${BLUE}http://localhost:5000/api/allergies/statistics${NC}"
echo -e "🗄️ Base de données PostgreSQL: ${BLUE}localhost:5432${NC}"
echo ""
echo -e "${YELLOW}📋 Commandes utiles:${NC}"
echo "  • Voir les logs: docker-compose logs -f web"
echo "  • Arrêter: docker-compose down"
echo "  • Redémarrer: docker-compose restart"
echo "  • Console DB: docker-compose exec db psql -U tp222_flask -d aliments_db"
echo ""
echo -e "${BLUE}🎮 Démonstration:${NC}"
echo "  python demo_allergies_complete.py"
echo ""
echo -e "${YELLOW}💡 Pour tester immédiatement le système IA:${NC}"
echo "  • Profil allergique: curl -s http://localhost:5000/api/allergies/users/3/profile | jq"
echo "  • Vérification risque: curl -s http://localhost:5000/api/allergies/check/3/16 | jq"
echo "  • Statistiques globales: curl -s http://localhost:5000/api/allergies/statistics | jq"
echo ""
echo "============================================================"
