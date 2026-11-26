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
from item import Item, Equipable, Consumable


class Game:
    def __init__(self, mongo_url: str):
        self.mongoClient = pymongo.MongoClient(mongo_url)
        self.db = self.mongoClient["game_db"]
        self.player = None
        self.vague = None

    def SaveGame(self) -> None:
        if self.player is None:
            return
        doc = {
            "player_name": self.player.name,
            "score": self.player.score,
            "equipe": [self._team_member_to_doc(c)
                       for c in self.player.team],
            "monsters": ([self._monster_to_doc(m)
                          for m in self.vague.monsters]
                         if self.vague is not None else []),
            "inventaire": [item.name for item in self.player.inventory],
        }
        self.db["saves"].insert_one(doc)

    def LoadGame(self, player_name: str) -> None:
        doc = self.db["saves"].find_one({"player_name": player_name})
        if doc is None:
            return
        team = [self._character_from_save(save) for save in doc["equipe"]]
        inventory = [self._item_from_db(name) for name in doc["inventaire"]]
        self.player = Player(doc["player_name"], team=team,
                             inventory=inventory, score=doc["score"])

    def LaunchGame(self) -> None:
        name = input("Nom du joueur : ")
        self.player = Player(name)
        self.player.CreateTeam(self._team_from_db())
        self.vague = Vague()
        while self.player.IsTeamAlive():
            self.vague.vague_actuel += 1
            self.vague.PickEnemies(self.vague, self._enemies_from_db())
            self.vague.PlayVague(self.player)
            if self.player.IsTeamAlive():
                self.player.score += 1
            self.SaveGame()

    def ShowLeaderboard(self) -> None:
        for doc in self.db["scores"].find().sort("score", -1).limit(10):
            print(f"{doc['player_name']} : {doc['score']}")

    def Exit(self) -> None:
        self.mongoClient.close()

    def _team_from_db(self) -> list[Character]:
        team = []
        for doc in self.db["characters"].find():
            team.append(Character(doc["name"], doc["hp"], doc["attack"],
                                  doc["defense"]))
        return team

    def _enemies_from_db(self) -> list[Enemy]:
        enemies = []
        for doc in self.db["monsters"].find():
            enemies.append(Enemy(doc["name"], doc["hp"], doc["attack"],
                                 doc["defense"]))
        return enemies

    def _team_member_to_doc(self, character: Character) -> dict:
        return {"name": character.name, "hp": character.hp,
                "equipement": [item.name for item in character.equipement]}

    def _monster_to_doc(self, monster: Enemy) -> dict:
        return {"name": monster.name, "hp": monster.hp}

    def _character_from_save(self, save: dict) -> Character:
        doc = self.db["characters"].find_one({"name": save["name"]})
        character = Character(doc["name"], doc["hp"], doc["attack"],
                              doc["defense"], hp=save["hp"])
        for name in save["equipement"]:
            character.EquipItem(self._item_from_db(name))
        return character

    def _item_from_db(self, name: str) -> Item:
        doc = self.db["items"].find_one({"name": name})
        stats = doc.get("effect", {})
        if doc.get("consumable"):
            return Consumable(doc["name"], doc.get("description", ""), 0,
                              doc["rarity"], doc["item_type"], stats)
        return Equipable(doc["name"], doc.get("description", ""), 0,
                         doc["rarity"], doc["item_type"], stats)
