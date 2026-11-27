# Character : personnage du joueur
# 	hérite d'Entity
# 	constructeur : créer le perso comme une Entity
# 		equipement = objets portés (vide par défaut)
# 	attack (propriété) : attaque de base + bonus des équipements
# 	defense (propriété) : défense de base + bonus des équipements
# 	EquipItem(item) : équiper un objet
# 		ancien = objet déjà sur ce slot
# 		si ancien existe : le déséquiper
# 		ajouter item
# 	UnequipItem(item) : retirer l'objet s'il est porté
# 	IsSlotAvailable(slot_name) : vrai si le slot est vide
# 	GetEquipment(slot_name) : objet sur ce slot ou None
# 	ProjectDamage(target) : dégâts prévus (sans attaquer)
# 	PlayTurn() : rien ici, Vague gère le tour

from Entity import Entity
from item import Equipable


class Character(Entity):
    def __init__(self, name: str, max_hp: int, attack: int, defense: int,
                 equipement: list[Equipable] | None = None,
                 hp: int | None = None):
        super().__init__(name, max_hp, attack, defense, hp)
        self.equipement = equipement if equipement is not None else []

    @property
    def attack(self) -> int:
        bonus = sum(item.stats.get("attack", 0) for item in self.equipement)
        return self._attack + bonus

    @property
    def defense(self) -> int:
        bonus = sum(item.stats.get("defense", 0) for item in self.equipement)
        return self._defense + bonus

    def EquipItem(self, item: Equipable) -> None:
        current = self.GetEquipment(item.item_type)
        if current is not None:
            self.UnequipItem(current)
        self.equipement.append(item)

    def UnequipItem(self, item: Equipable) -> None:
        if item in self.equipement:
            self.equipement.remove(item)

    def IsSlotAvailable(self, slot_name: str) -> bool:
        return self.GetEquipment(slot_name) is None

    def GetEquipment(self, slot_name: str) -> Equipable | None:
        for item in self.equipement:
            if item.item_type == slot_name:
                return item
        return None

    def ProjectDamage(self, target: Entity) -> int:
        return max(1, self.attack - target.defense)

    def PlayTurn(self) -> None:
        pass
