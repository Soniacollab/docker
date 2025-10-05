# TP — Ludothèque (FastAPI + PostgreSQL + pgAdmin + Nginx)

## Lancer le projet
```bash
docker compose build
docker compose up -d
Frontend : http://localhost:8080

API : http://localhost:8000

Swagger : http://localhost:8000/docs

pgAdmin : http://localhost:5050

Email : admin@example.com

Mot de passe : admin

Variables d’environnement
Fichier env/app.env :

text
Copy code
DATABASE_URL=postgresql+psycopg://appuser:apppass@db:5432/appdb
Tester l’API
bash
Copy code
# Santé API
curl http://localhost:8000/health

# Créer un jeu
curl -X POST http://localhost:8000/games \
-H "Content-Type: application/json" \
-d '{"name":"Uno","description":"Jeu rapide","age":7,"players":"2-6","duration":20}'

# Lister les jeux
curl http://localhost:8000/games
Vérifier l’UI
Accéder à http://localhost:8080

Ajouter au moins 3 jeux via le formulaire

Vérifier qu’ils s’affichent et dans pgAdmin (table games)

Vérification des conteneurs
bash
Copy code
docker ps          # voir app, db, pgadmin, web Up
docker compose logs -f app
docker compose logs -f db
Dépannage rapide
Ports déjà utilisés → modifier dans docker-compose.yml

pgAdmin ne se connecte pas → host = db

Changement non pris en compte → docker compose up --build

Résumé
4 services Docker interconnectés

API FastAPI /games fonctionnelle

Frontend Nginx dynamique

Base PostgreSQL persistante + pgAdmin