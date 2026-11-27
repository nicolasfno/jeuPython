from __future__ import annotations

import random
from abc import ABC, abstractmethod

from items import Equipable, Item


class Entity(ABC):
	def __init__(
		self,
		name: str,
		hp: int,
		maxHp: int,
		attack: int,
		defense: int,
	) -> None:
		if maxHp < 0:
			raise ValueError("maxHp doit être positif ou nul.")
		self.name = name
		self.maxHp = maxHp
		self.hp = min(max(hp, 0), maxHp)
		self.attack = attack
		self.defense = defense

	def IsAlive(self) -> bool:
		return self.hp > 0

	def TakeDamage(self, amount: int) -> None:
		self.hp = max(0, self.hp - max(0, amount))

	def Heal(self, amount: int) -> None:
		self.hp = min(self.maxHp, self.hp + max(0, amount))

	def Attack(self, target: Entity) -> int:
		damage = max(1, self.attack - target.defense)
		target.TakeDamage(damage)
		return damage

	@abstractmethod
	def PlayTurn(self) -> object:
		raise NotImplementedError


class Character(Entity):
	def __init__(
		self,
		name: str,
		hp: int,
		maxHp: int | None = None,
		attack: int = 0,
		defense: int = 0,
		equipement: list[Equipable] | None = None,
		max_hp: int | None = None,
	) -> None:
		if maxHp is None:
			maxHp = max_hp if max_hp is not None else hp
		super().__init__(name, hp, maxHp, attack, defense)
		self.equipement: list[Equipable] = []
		for item in equipement or []:
			self.EquipItem(item)

	def EquipItem(self, item: Equipable) -> Equipable | None:
		previous = None
		if not self.IsSlotAvailable(item.item_type):
			previous = self.GetEquipment(item.item_type)
			self.UnequipItem(previous)
		self.equipement.append(item)
		self.attack += item.stats.get("attack", 0)
		self.defense += item.stats.get("defense", 0)
		return previous

	def UnequipItem(self, item: Equipable) -> None:
		if item not in self.equipement:
			raise ValueError(f"{item.name} n'est pas équipé sur {self.name}.")
		self.equipement.remove(item)
		self.attack -= item.stats.get("attack", 0)
		self.defense -= item.stats.get("defense", 0)

	def IsSlotAvailable(self, slot_name: str) -> bool:
		return all(item.item_type != slot_name for item in self.equipement)

	def GetEquipment(self, slot_name: str) -> Equipable:
		for item in self.equipement:
			if item.item_type == slot_name:
				return item
		raise LookupError(f"Aucun équipement dans l'emplacement « {slot_name} ».")

	def ProjectDamage(self, target: Entity) -> int:
		return max(1, self.attack - target.defense)

	def PlayTurn(self, target: Entity | None = None) -> int:
		if target is None or not self.IsAlive() or not target.IsAlive():
			return 0
		damage = self.ProjectDamage(target)
		target.TakeDamage(damage)
		return damage

	def __str__(self) -> str:
		return (
			f"{self.name} — PV {self.hp}/{self.maxHp} "
			f"— ATQ {self.attack} — DEF {self.defense}"
		)


class Enemy(Entity):
	def __init__(
		self,
		name: str,
		hp: int,
		maxHp: int | None = None,
		attack: int = 0,
		defense: int = 0,
		dropables: list[Item] | None = None,
		max_hp: int | None = None,
	) -> None:
		if maxHp is None:
			maxHp = max_hp if max_hp is not None else hp
		super().__init__(name, hp, maxHp, attack, defense)
		self.dropables = list(dropables or [])

	def DropLoot(self, item_multiplier: float = 1.0) -> list[Item]:
		return [
			item
			for item in self.dropables
			if random.random() < min(1.0, item.dropRate * item_multiplier)
		]

	def PlayTurn(self, targets: list[Character] | None = None) -> str:
		living_targets = [target for target in targets or [] if target.IsAlive()]
		if not self.IsAlive() or not living_targets:
			return ""
		target = random.choice(living_targets)
		damage = self.Attack(target)
		return f"{self.name} attaque {target.name} et inflige {damage} dégâts."

	def __str__(self) -> str:
		return (
			f"{self.name} — PV {self.hp}/{self.maxHp} "
			f"— ATQ {self.attack} — DEF {self.defense}"
		)
