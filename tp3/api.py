import os
import redis
from flask import Flask, jsonify
from app import addition

# Création de l'application Flask
api = Flask(__name__)

# Connexion au serveur Redis
# REDIS_HOST permet de changer l'adresse du serveur Redis
cache = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379)

# Route pour vérifier que l'API fonctionne
@api.get("/health")
def health():
    # Retourne une réponse avec l'état "ok"
    return jsonify(status="ok")

# Route pour additionner deux nombres
@api.get("/add/<int:a>/<int:b>")
def add(a, b):
    # Incrémente le compteur des calculs dans Redis
    count = cache.incr("calculs")

    # Retourne le résultat de l'addition et le nombre de calculs
    return jsonify(result=addition(a, b), calculs=count)