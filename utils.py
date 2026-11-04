#   connexion base de donnees et requetes mongodb
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["jeu_cli"]

COL_CHARACTERS = "characters"
COL_MONSTERS = "monsters"
COL_SCORES = "scores"

# get_characters
    # recuperer tous les documents de la collection characters
    # renvoyer sous forme de liste
#   recuperer les heros dans la base
def get_characters():
    return list(db[COL_CHARACTERS].find())

# get_monsters
    # recuperer tous les documents de la collection monsters
    # renvoyer sous forme de liste

def get_monsters():
    return list(db[COL_MONSTERS].find())

# get_scores
    # recuperer tous les documents de la collection scores
    # trier par vagues decroissant
    # renvoyer sous forme de liste
def get_scores():
    return list(db[COL_SCORES].find().sort("vagues", -1))

# save_score(username, vagues)
    # creer document avec le pseudo et le nombre de vagues
    # inserer le document dans la collection scores
# sauvegardes le score a la fin de la partie
def save_score(username, vagues):
    db[COL_SCORES].insert_one({"username": username, "vagues": vagues})


