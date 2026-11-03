#   connexion base de donnees et requetes mongodb
from django.contrib.gis import db
from pymongo import MongoClient

#   connexion directe
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "rpg_game"
COL_CHARACTERS = "characters"
COL_MONSTERS = "monsters"
COL_SCORES = "scores"
TEAM_SIZE = 3

# get_characters
    # recuperer tous les documents de la collection characters
    # renvoyer sous forme de liste
#   recuperer les heros dans la base
def get_characters():
    return list(db[COL_CHARACTERS].find())

