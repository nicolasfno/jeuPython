#   gestion de la partie et des combats

import random
import time
import utils
#from models import Hero, Monstre

# afficher_liste_heros(heros_db)
    # parcourir la liste des heros
    # afficher numero nom et stats de chaque heros
#   afficher les choix de heros disponibles
def afficher_liste_heros(heros_db):
    print("\n--- CHOISIS TON HEROS ---")
    for i, h in enumerate(heros_db, 1):
        print(f"{i}. {h['nom']} (PV: {h['pv_max']} | ATQ: {h['attaque']} | VIT: {h['vitesse']})")

# choisir_hero
    # recuperer la liste des heros depuis mongodb
    # afficher la liste
    # demander un numero valide au joueur
    # creer et renvoyer l'objet Hero
#   faire choisir un heros au joueur
def choisir_hero():
    heros_db = utils.get_characters()
    afficher_liste_heros(heros_db)

    choix = input("Entre le numero de ton choix : ")
    while not (choix.isdigit() and 1 <= int(choix) <= len(heros_db)):
        choix = input("Choix invalide, recommence : ")

    donnees = heros_db[int(choix) - 1]
    return Hero(donnees["nom"], donnees["pv_max"], donnees["attaque"], donnees["vitesse"])

# generer_monstre
    # recuperer la liste des monstres depuis mongodb
    # en piocher un au hasard
    # creer et renvoyer l'objet Monstre
#   creer un monstre aleatoire pour le combat
def generer_monstre():
    monstres_db = utils.get_monsters()
    data = random.choice(monstres_db)
    return Monstre(data["nom"], data["pv_max"], data["attaque"], data["vitesse"])

# afficher_attaque(attaquant, defenseur)
    # afficher qui attaque qui et les degats infliges
    # afficher les pv restants du defenseur
#   afficher le resume du coup porte
def afficher_attaque(attaquant, defenseur):
    print(f"{attaquant.nom} attaque {defenseur.nom} et inflige {attaquant.attaque} degats !")
    print(f"Il reste {defenseur.pv}/{defenseur.pv_max} PV a {defenseur.nom}.")

# executer_tour(attaquant, defenseur)
    # pause de une seconde avec sleep
    # attaquant frappe defenseur
    # afficher l'attaque
#   jouer un tour d'attaque entre deux combattants
def executer_tour(attaquant, defenseur):
    time.sleep(1)
    attaquant.attaquer(defenseur)
    afficher_attaque(attaquant, defenseur)

# afficher_debut_vague(numero_vague, monstre)
    # afficher le numero de la vague
    # afficher le nom et les pv du monstre
#   annoncer l'arrivee d'un nouveau monstre
def afficher_debut_vague(numero_vague, monstre):
    print("\n" + "=" * 30)
    print(f"--- VAGUE {numero_vague} ---")
    print(f"Un {monstre.nom} sauvage apparait ! (PV: {monstre.pv})")
    print("=" * 30)

# afficher_victoire_vague(hero, monstre)
    # afficher que le monstre est battu
    # afficher les pv restants du heros
#   annoncer la victoire de la vague
def afficher_victoire_vague(hero, monstre):
    print(f"\n{monstre.nom} est vaincu !")
    print(f"Ton heros a encore {hero.pv}/{hero.pv_max} PV.")

# combattre_monstre(hero, monstre)
    # tant que hero et monstre sont vivants
        # determiner qui commence selon la vitesse
        # premier attaque second
        # si second vivant il attaque premier
#   boucle du combat jusqu'a la mort d'un des deux
def combattre_monstre(hero, monstre):
    while hero.est_vivant() and monstre.est_vivant():
        if hero.vitesse >= monstre.vitesse:
            premier, second = hero, monstre
        else:
            premier, second = monstre, hero

        executer_tour(premier, second)

        if second.est_vivant():
            executer_tour(second, premier)

# afficher_debut_partie(username, hero)
    # afficher message de bienvenue avec pseudo et heros
#   afficher l'accueil de la partie
def afficher_debut_partie(username, hero):
    print(f"\nBienvenue {username} ! Tu joues la classe {hero.nom}.")

# afficher_game_over(vagues)
    # afficher ecran de game over
    # afficher nombre de vagues reussies
    # attendre appui sur entree
#   afficher l'ecran de fin de partie
def afficher_game_over(vagues):
    print("\n" + "#" * 30)
    print("GAME OVER ! Ton heros est mort.")
    print(f"Tu as survecu a {vagues} vague(s).")
    print("#" * 30)
    input("\nAppuie sur Entree pour revenir au menu...")

# lancer_partie
    # demander un username valide
    # choisir le heros
    # initialiser les vagues a zero
    # tant que heros vivant
        # generer monstre et annoncer vague
        # lancer combat
        # si heros vivant ajouter 1 vague
    # afficher game over
    # sauvegarder le score
#   deroulement complet d'une partie
def lancer_partie():
    username = input("\nEntre ton pseudo : ").strip()
    while len(username) == 0:
        username = input("Le pseudo ne peut pas etre vide : ").strip()

    hero = choisir_hero()
    afficher_debut_partie(username, hero)

    vagues_reussies = 0

    while hero.est_vivant():
        monstre = generer_monstre()
        afficher_debut_vague(vagues_reussies + 1, monstre)

        combattre_monstre(hero, monstre)

        if hero.est_vivant():
            vagues_reussies += 1
            afficher_victoire_vague(hero, monstre)
            time.sleep(1)

    afficher_game_over(vagues_reussies)
    utils.save_score(username, vagues_reussies)