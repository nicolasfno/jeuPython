# Player : le joueur (équipe + inventaire)
# 	constructeur : name, team, inventory, score
# 		team et inventory vides par défaut, score = 0
# 	CreateTeam(characters) : équipe = 3 premiers personnages
# 	PickCharacter() : renvoyer un vivant au hasard
# 		si équipe morte : renvoyer None
# 	IsTeamAlive() : vrai si au moins un membre vivant
# 	CheckInventory() : afficher l'inventaire
# 		si vide : afficher message
# 	UseItem(item, target) : utiliser un consommable
# 		si item absent ou non consommable : rien
# 		sinon : item.Use(target) + retirer de l'inventaire

import random

from charactere import Character
from item import Item, Consumable, Equipable

class Player:
    def __init__(self, name: str, team: list[Character] | None = None,
                 inventory: list[Item] | None = None, score: int = 0):
        self.name = name
        self.team = team if team is not None else []
        self.inventory = inventory if inventory is not None else []
        self.score = score

    def CreateTeam(self, characters: list[Character]) -> None:
        self.team = list(characters)

    def pickCharacter(self) -> Character | None:
        alive = [c for c in self.team if c.IsAlive()]
        if not alive:
            return None
        return random.choice(alive)

    def isTeamAlive(self) -> bool:
        return any(c.IsAlive() for c in self.team)


    def CheckInventory(self, item_name: str) -> Item | None:
        if not self.inventory: 
            print("l'inventaire est vide.")
            return None
        for item in self.inventory: print(item.name)
        return None

    def useItem(self, item: Item, target: Character) -> None:
       if item not in self.inventory:
           return
       if isinstance(item, Consumable): return
           item.Use(target)
           self.inventory.remove(item)
