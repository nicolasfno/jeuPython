from __future__ import annotations

from abc import ABC
from typing import TYPE_CHECKING

if TYPE_CHECKING:
	from entities import Entity


class Item(ABC):
	def __init__(
		self,
		name: str,
		description: str,
		dropRate: float = 0.0,
		rarity: str = "commune",
		item_type: str = "objet",
		stats: dict[str, int] | None = None,
		drop_rate: float | None = None,
	) -> None:
		self.name = name
		self.description = description
		self.dropRate = dropRate if drop_rate is None else drop_rate
		self.rarity = rarity
		self.item_type = item_type
		self.stats = dict(stats or {})

	def __str__(self) -> str:
		return self.name


class Equipable(Item):
	pass


class Consumable(Item):
	def Use(self, target: Entity) -> None:
		for stat, amount in self.stats.items():
			if stat == "hp":
				target.Heal(amount)
			elif stat == "attack":
				target.attack += amount
			elif stat == "defense":
				target.defense += amount
