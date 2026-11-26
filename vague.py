# Vague : un combat équipe vs monstres
# 	constructeur : vague_actuel, monsters (vide par défaut)
# 	PickEnemies(vague, pool) : choisir les monstres
# 		si pool vide : rien
# 		sinon : autant de monstres que vague.GetDifficulty()
# 	GetDifficulty() : (vague_actuel - 1) // 5 + 1
# 	PlayVague(player) : dérouler le combat
# 		Boucle tant que monstres vivants et équipe vivante :
# 			chaque perso vivant attaque le 1er monstre vivant
# 			chaque monstre vivant : PlayTurn(player.team)
# 		renvoyer : équipe vivante ?
# 	_first_monster_alive() : 1er monstre vivant ou None

import random

import Enemy
from Entity import Entity
class Vague:
    def __init__(self, vague_actuel: int= 1, monstres: list[Enemy] | None = None):
        self.vague_actuel = vague_actuel
        self.monstres = monstres if monstres is not None else []

    def PickEnemies(self, pool: list[Enemy]) -> None:
        if not pool:
            return
        self.monstres = [random.choice(pool)]

    def getDifficulty(self) -> int:
        return (self.vague_actuel - 1)/ 5 + 1

    def PlayVague(self, player: "player") -> bool:
        while any(m.IsAlive() for m in self.monstres) and player.isTeamAlive():
            for character in [c for c in player.team if c.IsAlive()]:
                target = self._first_monster_alive()
                if target is None:
                    break
                character.Attack(target)
                for monster in [m for m in self.monstres if m.IsAlive()]:
                    monster.PlayTurn(player.team)
                return player.isTeamAlive()

    def _first_monster_alive(self) -> Enemy | None:
        for monster in self.monstres:
            if monster.IsAlive():
                return monster
        return None
