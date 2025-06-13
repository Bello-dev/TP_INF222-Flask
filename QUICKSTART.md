## 🚀 GUIDE DE DÉMARRAGE RAPIDE

### **Méthode 1 : Déploiement Automatique (Recommandé)**

```bash
# 1. Cloner le projet (si nécessaire)
git clone <votre-repo-url>
cd TP_222_Flask

# 2. Lancer le déploiement automatique
./deploy.sh
```

**Résultat attendu :**
```
✅ Base de données peuplée
🎉 DÉPLOIEMENT RÉUSSI !
🌐 Interface Swagger: http://localhost:5000/swagger-ui/
🔗 API de base: http://localhost:5000/api/
📊 Statistiques allergies: http://localhost:5000/api/allergies/statistics
```

### **Méthode 2 : Déploiement Manuel (Étape par Étape)**

#### **Étape 1 : Vérifier les prérequis**
```bash
# Vérifier Docker
docker --version
docker-compose --version

# Vérifier les ports disponibles
sudo lsof -i :5000 :5432
```

#### **Étape 2 : Construire et démarrer**
```bash
# Nettoyer l'environnement précédent
docker-compose down -v

# Construire et démarrer les conteneurs
docker-compose up -d --build

# Vérifier l'état des conteneurs
docker-compose ps
```

#### **Étape 3 : Initialiser la base de données**
```bash
# Attendre que PostgreSQL soit prêt
docker-compose logs db

# Initialiser les migrations
docker-compose exec web flask db init
docker-compose exec web flask db migrate -m "Initial migration"
docker-compose exec web flask db upgrade
```

#### **Étape 4 : Peupler les données**
```bash
# Données de base (utilisateurs, catégories, aliments)
docker-compose exec web python seeder.py

# Données d'allergies pour la démonstration IA
docker-compose exec web python populate_allergies_simple.py
```

#### **Étape 5 : Tester l'application**
```bash
# Test de l'API
curl -s http://localhost:5000/api/allergies/statistics | python -m json.tool

# Démonstration complète
python demo_allergies_complete.py
```

### **🎯 Accès aux Interfaces**

- **🌐 Swagger UI** : http://localhost:5000/swagger-ui/
- **🔗 API de base** : http://localhost:5000/api/
- **📊 Statistiques allergies** : http://localhost:5000/api/allergies/statistics
- **🗄️ PostgreSQL** : localhost:5432

### **⚡ Commandes Utiles de Maintenance**

```bash
# Voir les logs en temps réel
docker-compose logs -f web
docker-compose logs -f db

# Redémarrer un service
docker-compose restart web

# Accéder au shell du conteneur
docker-compose exec web bash

# Console PostgreSQL
docker-compose exec db psql -U tp222_flask -d aliments_db

# Arrêter tous les services
docker-compose down

# Nettoyage complet
docker-compose down -v
docker system prune -f
```

### **🛠️ Résolution de Problèmes**

#### **Port déjà utilisé**
```bash
# Identifier le processus
sudo lsof -i :5000
sudo lsof -i :5432

# Arrêter le processus (remplacer PID)
sudo kill -9 <PID>
```

#### **Base de données vide**
```bash
# Repeupler les données
docker-compose exec web python seeder.py
docker-compose exec web python populate_allergies_simple.py
```

#### **API inaccessible**
```bash
# Vérifier les conteneurs
docker-compose ps

# Voir les logs d'erreur
docker-compose logs web

# Redémarrer les services
docker-compose restart
```

### **🧪 Tests de Validation**

```bash
# Test API de base
curl -s http://localhost:5000/ | head -5

# Test endpoint allergies
curl -s http://localhost:5000/api/allergies/statistics

# Démonstration complète
python demo_allergies_complete.py

# Test Swagger UI (navigateur)
firefox http://localhost:5000/swagger-ui/
```
