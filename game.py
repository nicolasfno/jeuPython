# Game : cœur du jeu (player + vague + Mongo)
# 	constructeur : connexion Mongo, base "game_db"
# 		player = None, vague = None
# 	SaveGame() : enregistrer la partie dans "saves"
# 		si player absent : rien
# 		sinon : player_name, score, equipe, monsters, inventaire
# 	LoadGame(player_name) : charger la partie
# 		si sauvegarde absente : rien
# 		sinon : reconstruire Player (équipe, équipement, inventaire, score)
# 	LaunchGame() : lancer la partie
# 		nom -> Player, CreateTeam("characters"), Vague()
# 		Boucle tant que équipe vivante :
# 			vague_actuel + 1, PickEnemies(vague, "monsters")
# 			PlayVague(player)
# 			si équipe survit : score + 1
# 			SaveGame()
# 	ShowLeaderboard() : 10 meilleurs scores de "scores"
# 	Exit() : fermer la connexion
# 	_team_from_db() : "characters" vers Character
# 	_enemies_from_db() : "monsters" vers Enemy
# 	_team_member_to_doc(c) : {name, hp, equipement}
# 	_monster_to_doc(m) : {name, hp}
# 	_character_from_save(save) : perso stats DB + hp sauvés + équipement
# 	_item_from_db(name) : Consumable ou Equipable depuis "items"

import pymongo

from player import Player
from charactere import Character
from enemy import Enemy
from vague import Vague

class Game:
    def __init__(self, mongo_url: str):
        self.mongoClient = pymongo.MongoClient(mongo_url)
        self.db = self.mongoClient["game_db"]
        self.player = None
        self.vague = None

def saveGame(self) -> None:
    if self.player is None:
        return
    doc = {"player_name": self.player.name, "score": self.player.score, "team": [{"name": c.name, "hp": c.hp} for c in self.player.team], "inventory": [{"name": i.name, "type": i.item_type} for i in self.player.inventory]}
    self.db["games"].insert_one(doc)

def loadGame(self, player_name: str) -> None:
    doc = self.db["games"].find_one({"player_name": player_name})
    if doc is None:
        return
    self.player = Player(name=doc["player_name"], score=doc["score"])

def lauchGame(self) -> None:
    name = input("Nom du joueur: ")
    self.player = Player(name)
    self.player.CreateTeam(self._team_from_db()[:3])
    self.vague = Vague()
    while self.player.isTeamAlive():
        self.vague.vague_actuel += 1
        self.vague.PickEnemies(self._enemies_from_db())
        self.vague.PlayVague(self.player)
        if self.player.isTeamAlive():
            self.player.score += 1
        self.saveGame()

def ShowLeaderboard(self) -> None:
    for doc in self.db["games"].find().sort("score", -1).limit(10):
        print(f"{doc['player_name']}: {doc['score']}")

def Exit(self) -> None:
    self.mongoClient.close()

def team_from_db(self) -> list[Character]:
    team = []
    for doc in self.db["characters"].find():
        team.append(Character(doc["name"], doc["maxHp"], doc["attack"], doc["defense"]))
    return team

def enemies_from_db(self) -> list[Enemy]:
    enemies = []
    for doc in self.db["monsters"].find():
        enemies.append(Enemy(doc["name"], doc["maxHp"], doc["attack"], doc["defense"]))
    return enemies
