# Enemy : monstre d'une vague
# 	hérite d'Entity
# 	constructeur : créer le monstre comme une Entity
# 		dropables = objets qui peuvent tomber (vide par défaut)
# 	DropLoot() : renvoyer le butin
# 		Pour chaque item de dropables :
# 			jet = random entre 1 et 100
# 			si jet <= item.dropRate : ajouter au butin
# 	PlayTurn(targets) : tour du monstre
# 		alive = cibles vivantes
# 		si alive vide : rien
# 		sinon : attaquer une cible vivante au hasard

import random

from Entity import Entity
from item import Item


class Enemy(Entity):
    def __init__(self, name: str, maxHp: int, attack: int, defense: int,
                 dropables: list[Item] | None = None, hp: int | None = None):
        super().__init__(name, maxHp, attack, defense, hp)
        self.dropables = dropables if dropables is not None else []

    def DropLoot(self) -> list[Item]:
        loot = []
        for item in self.dropables:
            if random.randint(1, 100) <= item.dropRate:
                loot.append(item)
        return loot

    def PlayTurn(self, targets: list[Entity]) -> None:
        alive = [target for target in targets if target.IsAlive()]
        if not alive:
            return
        target = random.choice(alive)
        self.Attack(target)
