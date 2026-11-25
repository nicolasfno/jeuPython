from

class Entity():
    def __init__(self,name:str,maxhp:int,attack:int,defense:int, hp:int):
        self.name = name
        self.maxhp = maxhp
        self.hp = hp
        self._attaque: int= attack
        self._defense: int = defense

@property
def attack(self) -> int:
        return self.attaque

@property
def defense(self) -> int:
        return self.defense


def islive(self) -> bool:
        return self.hp > 0

def TakeDamage(self, damage:int):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

def Heal(self, amount:int):
        self.hp += amount

def Attack(self, target: "Entity"):
        target.TakeDamage(self.attaque)

def playTurn(self, target: "Entity"):
        if self.is_alive():
            self.Attack(target)

