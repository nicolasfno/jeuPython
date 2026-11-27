# Entity : classe de base des combattants
# 	constructeur (name, max_hp, attack, defense, hp)
# 		si hp non fourni : hp = maxHp
# 		_attack = attack, _defense = defense
# 	attack (propriété) : renvoie _attack
# 	defense (propriété) : renvoie _defense
# 	IsAlive() : renvoie vrai si hp > 0
# 	TakeDamage(amount) : réduire les hp
# 		si hp passe sous 0 : hp = 0
# 	Heal(amount) : augmenter les hp
# 		si hp dépasse maxHp : hp = maxHp
# 	Attack(target) : attaquer la cible
# 		degats = max(1, attack - target.defense)
# 		target.TakeDamage(degats)
# 	PlayTurn() abstraite : à coder dans Enemy et Character

from abc import ABC, abstractmethod


class Entity(ABC):
    def __init__(self, name: str, max_hp: int, attack: int, defense: int,
                 hp: int | None = None):
        self.name = name
        self.maxHp = max_hp
        self.hp = max_hp if hp is None else hp
        self._attack = attack
        self._defense = defense

    def __str__(self) -> str:
        return (f"{self.name} - HP : {self.hp}/{self.maxHp} "
                f"- ATK : {self.attack} - DEF : {self.defense}")

    @property
    def attack(self) -> int:
        return self._attack

    @property
    def defense(self) -> int:
        return self._defense

    def IsAlive(self) -> bool:
        return self.hp > 0

    def TakeDamage(self, amount: int) -> None:
        self.hp = max(0, self.hp - max(0, amount))

    def Heal(self, amount: int) -> None:
        self.hp = min(self.maxHp, self.hp + max(0, amount))

    def Attack(self, target: "Entity") -> None:
        damage = max(1, self.attack - target.defense)
        target.TakeDamage(damage)

    @abstractmethod
    def PlayTurn(self) -> None:
        raise NotImplementedError
