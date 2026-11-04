#set-up de la base de donnees
from pymongo import MongoClient
from utils import COL_CHARACTERS, COL_MONSTERS, COL_SCORES
#connecter notre base
client = MongoClient("mongodb://localhost:27017/")
db = client["jeu_cli"]

COL_CHARACTERS = "characters"
COL_MONSTERS = "monsters"
COL_SCORES = "scores"

PERSONNAGES = [
    {"name": "Ichigo Kurosaki", "attack": 22, "defense": 8, "hp": 110, "vitesse":20},
    {"name": "Rukia Kuchiki", "attack": 18, "defense": 7, "hp": 85, "vitesse":16},
    {"name": "Byakuya Kuchiki", "attack": 21, "defense": 11, "hp": 95, "vitesse":22},
    {"name": "Toshiro Hitsugaya", "attack": 19, "defense": 9, "hp": 90, "vitesse":18},
    {"name": "Kenpachi Zaraki", "attack": 26, "defense": 14, "hp": 140, "vitesse":10},
    {"name": "Yoruichi Shihoin", "attack": 23, "defense": 6, "hp": 80, "vitesse":28},
    {"name": "Renji Abarai", "attack": 20, "defense": 10, "hp": 105, "vitesse":14},
    {"name": "Kisuke Urahara", "attack": 20, "defense": 12, "hp": 95, "vitesse":21},
    {"name": "Shunsui Kyoraku", "attack": 22, "defense": 10, "hp": 100, "vitesse":19},
    {"name": "Uryu Ishida", "attack": 21, "defense": 6, "hp": 85, "vitesse":23}
]

MONSTRES = [
    {"name": "Fishbone D (Hollow)", "attack": 12, "defense": 4, "hp": 55, "vitesse": 11},
    {"name": "Grand Fisher", "attack": 15, "defense": 7, "hp": 80, "vitesse": 13},
    {"name": "Menos Grande", "attack": 18, "defense": 15, "hp": 160, "vitesse": 6},
    {"name": "Grimmjowl Jaegerjaquez", "attack": 24, "defense": 11, "hp": 130, "vitesse": 21},
    {"name": "Mnoitra Gilga", "attack": 25, "defense": 15, "hp": 150, "vitesse": 12},
    {"name": "Ulquiorra Cifer", "attack": 22, "defense": 18, "hp": 150, "vitesse": 15},
    {"name": "Golem", "attack": 30, "defense": 25, "hp": 250},
    {"name": "Vampire", "attack": 22, "defense": 12, "hp": 150},
    {"name": "Loup-garou", "attack": 28, "defense": 18, "hp": 180},
    {"name": "Squelette", "attack": 15, "defense": 7, "hp": 90}
]

def init_db():
    db[COL_CHARACTERS].drop()
    db[COL_MONSTERS].drop()

    db[COL_CHARACTERS].insert_many(PERSONNAGES)
    db[COL_MONSTERS].insert_many(MONSTRES)

    if COL_SCORES not in db.list_collection_names():
        db.create_collection(COL_SCORES)

    print("Base de donnees initialisee avec succes !")

if __name__ == "__main__":
    init_db()
