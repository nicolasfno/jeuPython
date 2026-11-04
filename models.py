# gerer les personnages et les monstres

# __init__(nom, attack, defense, hp)
        # enregistrer le nom
        # enregistrer l'attaque
        # enregistrer la defense
        # enregistrer les pv
        # enregistrer les pv max
    #   initialiser les statistiques d'une entite

class Entite:
    def __init__(self, name, attack, defense, hp):
        self.name = name
        self.attack = attack
        self.defense = defense
        self.hp_max = hp
        self.hp = hp
# est_vivant
        # verifier si les pv actuels sont superieurs a zero
        # renvoyer vrai si vivant sinon faux
    #   verifier si l'entite est encore en vie
    def est_vivant(self):
        return self.hp > 0

    # subir_degats(degats)
        # soustraire les degats aux pv actuels
        # si les pv tombent sous zero les remettre a zero
    #   diminuer les pv selon les degats recus
    def subir_degats(self, degats):
        self.hp -= degats
        if self.hp < 0:
            self.hp =0

    # attaquer(cible)
        # infliger les points d'attaque a la cible
    #   faire des degats a une autre entite
    def attaquer(self, cible):
        cible.subir_degats(self.attack)



class Hero(Entite):

    # __init__(nom, pv_max, attaque, vitesse)
        # appeler le constructeur de la classe parente Entite
    #   creer un heros avec les stats de base
    
    def __init__(self, name, attack, defense, hp):
        super().__init__(name, attack, defense, hp)

  

class Monstre(Entite):

    # __init__(nom, pv_max, attaque, vitesse)
        # appeler le constructeur de la classe parente Entite
    #   creer un monstre avec les stats de base  

    def __init__(self, name, attack, defense, hp):
        super().__init__(name, attack, defense, hp)