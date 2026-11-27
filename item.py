# Item : classe de base des objets (abstraite)
# 	constructeur : name, description, drop_rate, rarity, item_type, stats
# 		drop_rate = chance de drop entre 0 et 1
# 		stats = dict des bonus (vide par défaut)
# 	Equipable : classe vide, sert de type
# 	Consumable :
# 		Use(target) : soigner la cible avec stats["hp"]

from abc import ABC

from Entity import Entity


class Item(ABC):
    def __init__(self, name: str, description: str, drop_rate: float,
                 rarity: str, item_type: str,
                 stats: dict[str, int] | None = None):
        self.name = name
        self.description = description
        self.dropRate = drop_rate
        self.rarity = rarity
        self.item_type = item_type
        self.stats = stats if stats is not None else {}

    def __str__(self) -> str:
        return f"{self.name} ({self.rarity})"


class Equipable(Item):
    pass


class Consumable(Item):
    def Use(self, target: Entity) -> None:
        target.Heal(self.stats.get("hp", 0))
