from __future__ import annotations

from copy import deepcopy
import random
from math import ceil
from typing import Callable

from entities import Character, Enemy
from player import Player


class Vague:
	def __init__(self, vague_actuel: int = 1, monsters: list[Enemy] | None = None):
		if vague_actuel < 1:
			raise ValueError("Le numéro de vague doit être supérieur ou égal à 1.")
		self.vague_actuel = vague_actuel
		self.monsters = list(monsters or [])

	def PickEnemies(self, vague: Vague) -> None:
		if not vague.monsters:
			raise ValueError("Aucun monstre disponible pour cette vague.")
		if len(vague.monsters) >= 3:
			selected = random.sample(vague.monsters, 3)
		else:
			selected = random.choices(vague.monsters, k=3)
		vague.monsters = [deepcopy(enemy) for enemy in selected]

	def PlayVague(
		self,
		player: Player,
		player_turn: Callable[[Character, list[Enemy]], tuple[bool, str]],
		show_events: Callable[[list[Character], list[str], list[Enemy]], None],
	) -> bool:
		while player.IsTeamAlive() and any(enemy.IsAlive() for enemy in self.monsters):
			events: list[str] = []
			for character in player.team:
				if not character.IsAlive():
					continue
				spent_turn, event = player_turn(character, self.monsters)
				if spent_turn and event:
					events.append(event)
				if not any(enemy.IsAlive() for enemy in self.monsters):
					break

			if player.IsTeamAlive():
				for enemy in self.monsters:
					event = enemy.PlayTurn(player.team)
					if event:
						events.append(event)

			show_events(player.team, events, self.monsters)

		return player.IsTeamAlive() and not any(
			enemy.IsAlive() for enemy in self.monsters
		)

	def GetDifficulty(self) -> int:
		return min(10, ceil(self.vague_actuel / 3))
