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

from enemy import Enemy


class Vague:
    def __init__(self, vague_actuel: int = 1,
                 monsters: list[Enemy] | None = None):
        self.vague_actuel = vague_actuel
        self.monsters = monsters if monsters is not None else []

    def PickEnemies(self, vague: "Vague", pool: list[Enemy]) -> None:
        if not pool:
            return
        count = vague.GetDifficulty()
        self.monsters = random.choices(pool, k=count)

    def GetDifficulty(self) -> int:
        return (self.vague_actuel - 1) // 5 + 1

    def PlayVague(self, player: "Player") -> bool:
        while any(m.IsAlive() for m in self.monsters) and player.IsTeamAlive():
            for character in [c for c in player.team if c.IsAlive()]:
                target = self._first_monster_alive()
                if target is None:
                    break
                character.Attack(target)
            for monster in [m for m in self.monsters if m.IsAlive()]:
                monster.PlayTurn(player.team)
        return player.IsTeamAlive()

    def _first_monster_alive(self) -> Enemy | None:
        for monster in self.monsters:
            if monster.IsAlive():
                return monster
        return None
