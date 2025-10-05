# Base Python
FROM python:3.12-slim

# Installer dépendances système
RUN apt-get update && apt-get install -y build-essential curl && rm -rf /var/lib/apt/lists/*

# Créer le dossier de l'application
WORKDIR /app

# Copier et installer les dépendances
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier tout le code Python
COPY src/ .

# Commande par défaut
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
