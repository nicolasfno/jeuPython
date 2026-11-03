#   gestion de la partie et des combats
import random
import time
import utils
from models import Hero, Monster

# lancer_partie
    # username = demander_username()
    # hero = choisir_hero()
    # vagues = boucle_vagues(hero)
    # sauvegarder le score via utils.save_score
    # afficher recapitulatif game over
    # pause pour retour au menu
#   orchestrateur pour lancer une partie complete

def Lancer_partie():
    username = demander_username()
    hero = choisir_hero()
    vagues = boucle_vagues(hero)
    enregistrer_score(username, vagues)
    afficher_recapitulatif(username, vagues)
    attendre_retour_menu()

    # demander_username
    # tant que username vide :
        # demander input
        # si pas vide : renvoyer username
#   demander et valider le pseudo du joueur

def demander_username():
    while True:
        username = input("Entrez votre pseudo: ").strip()
        if len(username) > 0:
            return username
        print("Le pseudo ne peut pas etre vide.")


# afficher_liste_heros(heros_data)
    # pour chaque hero dans heros_data :
        # afficher index, nom, pv, attaque
#   afficher les heros disponibles en base

def afficher_liste_heros(heros_data):
    print("=== LISTE DES HEROS ===")
    i = 1
    for hero in heros_data:
        print(f"{i}. {hero['name']} - PV: {hero['hp']}, Attaque: {hero['attack']}, Defense: {hero['defense']}")
        i += 1


# choisir_hero
    # recuperer la liste via utils.get_characters()
    # afficher_liste_heros(heros_data)
    # tant que choix non valide :
        # demander numero
        # si valide : creer objet Hero et renvoyer
#   faire choisir un heros au joueur

def choisir_hero():
    heros_data = utils.get_characters()
    afficher_liste_heros(heros_data)

    while True:
        choix = input("Faite votre choix: ")
        if choix.isdigit() and 1 <= int(choix) <= len(heros_data):
            h = heros_data[int(choix) - 1]
            return Hero(h["nom"], h["pv_max"], h["attaque"], h["vitesse"])
        print("Choix invalide.")

# tirer_monstre_aleatoire(monstres_data)
    # choisir un element dans monstres_data
    # renvoyer element
#   tirer au sort un monstre

def tirer_monstre_aleatoire(monstres_data):
    return random.choice(monstres_data)

#   creer un monstre
    # creer objet Monstre depuis dictionnaire
    # renvoyer objet
#   creer l'objet Monstre
def monstre(data):
    return creer_Monstre(data["nom"], data["pv_max"], data["attaque"], data["vitesse"])


# generer_monstre
    # monstres_data = utils.get_monsters()
    # data = tirer_monstre_aleatoire(monstres_data)
    # renvoyer instancier_monstre(data)
#   recuperer et instancier un monstre aleatoire
def generer_monstre():
    monstres_data = utils.get_monsters()
    data = tirer_monstre_aleatoire(monstres_data)
    return creer_Monstre(data)

# afficher_details_attaque(attaquant, defenseur)
    # afficher message degats
    # afficher message pv restants
#   afficher les infos de l'attaque
def afficher_details_attaque(attaquant, defenseur):
    print(f"{attaquant.nom} attaque {defenseur.nom} et inflige {attaquant.attaque} degats.")
    print(f"PV restants de {defenseur.nom} : {defenseur.pv}")

    # attendre_delai_action
    # pause de 1 seconde
#   mettre un delai pour la lisibilite
def attendre_delai_action():
    time.sleep(1)

# tour_attaque(attaquant, defenseur)
    # attaquant.attaquer(defenseur)
    # afficher_details_attaque(attaquant, defenseur)
    # attendre_delai_action()
#   faire une attaque simple
def tour_attaque(attaquant, defenseur):
    attaquant.attaquer(defenseur)
    afficher_details_attaque(attaquant, defenseur)
    attendre_delai_action()    

# afficher_apparition_monstre(nom)
    # afficher texte apparition
#   afficher l'apparition du monstre
def afficher_apparition_monstre(nom):
    print(f"\n--- Un {nom} apparait ! ---")

# hero_est_plus_rapide(hero, monstre)
    # comparer vitesse hero et monstre
    # renvoyer resultat
#   verifier qui attaque en premier
def hero_est_plus_rapide(hero, monstre):
    return hero.vitesse >= monstre.vitesse

# executer_echange_coups(premier, second)
    # tour_attaque(premier, second)
    # si second.est_vivant() : tour_attaque(second, premier)
#   executer un round de deux attaques
def executer_echange_coups(premier, second):
    tour_attaque(premier, second)
    if second.est_vivant():
        tour_attaque(second, premier)


# combat(hero, monstre)
    # afficher_apparition_monstre(monstre.nom)
    # tant que hero.est_vivant() et monstre.est_vivant() :
        # si hero_est_plus_rapide(hero, monstre) :
            # executer_echange_coups(hero, monstre)
        # sinon :
            # executer_echange_coups(monstre, hero)
    # renvoyer hero.est_vivant()
#   gerer l'integralite d'un combat
def combat(hero, monstre):
    afficher_apparition_monstre(monstre.nom)

    while hero.est_vivant() and monstre.est_vivant():
        if hero_est_plus_rapide(hero, monstre):
            executer_echange_coups(hero, monstre)
        else:
            executer_echange_coups(monstre, hero)

    return hero.est_vivant()

