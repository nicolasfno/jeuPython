from __future__ import annotations

from entities import Character
from items import Item


class Player:
	def __init__(
		self,
		name: str,
		score: int = 0,
		team: list[Character] | None = None,
		inventory: list[Item] | None = None,
	) -> None:
		self.name = name
		self.score = score
		self.team = list(team or [])
		self.inventory = list(inventory or [])

	def CreateTeam(self, team: list[Character]) -> None:
		if len(team) != 3:
			raise ValueError("L'équipe du joueur doit contenir exactement 3 personnages.")
		self.team = list(team)

	def PickCharacter(
		self,
		available_characters: list[Character],
		index: int,
	) -> Character:
		if index < 0 or index >= len(available_characters):
			raise IndexError("Personnage sélectionné invalide.")
		return available_characters.pop(index)

	def IsTeamAlive(self) -> bool:
		return any(character.IsAlive() for character in self.team)

	def CheckInventory(self) -> bool:
		return bool(self.inventory)

	def UseItem(self, item: Item) -> bool:
		if item not in self.inventory:
			return False
		self.inventory.remove(item)
		return True
