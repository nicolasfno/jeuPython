#   afficher le menu et appeller les fichier necessaire

import game
import utils

#   afficher_menu
#     Écrire le titre "=== MENU ==="
#     Écrire le choix 1 : lancer une partie
#     Écrire le choix 2 : tableau des scores
#     Écrire le choix 3 : quitter

def afficher_menu():
    print("=== MENU ===")
    print("1.lancer une partie")
    print("2.tableau des scores")
    print("3.quitter")


#   demander_choix
#     Demander la saisie de l'utilisateur
#     Renvoyer la réponse

def demander_choix():
    return input("Veuillez entrer un choix: ")



#   choix_est_valide(choix)
#     Vérifier si le choix est dans ["1", "2", "3"]
#     Renvoyer Vrai si présent, Faux sinon

def choix_est_valide(choix):
    return choix in ["1", "2", "3"]


#   afficher_scores
    #   Récupérer les scores via utils.get_scores()
    #   Écrire le titre "=== TABLEAU DES SCORES ==="

    #   SI aucun score :
        #   Écrire "pour le moment il n'y a pas de scores."
    #   SINON :
        #   Pour chaque score dans la liste :
        #   Afficher son rang, son pseudo et ses vagues

    #   Attendre appui sur entrée pour pause

#   afficher le tableau des scores
def afficher_scores(scores):
    print("=== TABLEAU DES SCORES ===")
    
    if not scores:
        print("pour le moment il n'y a pas de scores.")
    else:
        i = 1
        for s in scores:
            print(f"{i}. {s.get('username', 'Inconnu')} : {s.get('vagues', s.get('score', 0))} vagues")
            i += 1

    input("appuie sur entree pour retour au menu...")


#   voir_tableau_scores
    #   Récupérer les scores via utils.get_scores()
    #   Appeler afficher_scores(scores)
    
#def voir_tableau_scores():
 #   scores = utils.get_scores()
  #  afficher_scores(scores)
   # retour_menu()

#retour_menu
    #   afficher message de retour au menu
def retour_menu():
    print("appuier sur entree pour retour au menu...")



#   executer_choix(choix) de l'utilisateur
    #   SI choix == "1" :
        #Lancer game.lancer_partie()
        #   Renvoyer Vrai
    #   SINON SI choix == "2" :
        #   Appeler voir_tableau_scores()
        #   Renvoyer Vrai
    #   SINON SI choix == "3" :
        #   Afficher "Au revoir !"
        #   Renvoyer Faux

def executer_choix(choix):
    if choix == "1":
        game.lancer_partie()
        return True
    elif choix == "2":
        afficher_scores(utils.get_scores())
        return True
    elif choix == "3":
        print("Au revoir !")
        return False


# Fonction menu
    # continuer = Vrai
        #   Tant que continuer est Vrai :
            #   Appeler afficher_menu()
            #   choix = demander_choix()
            #Si non choix_est_valide(choix) :
                #Afficher message d'erreur
                #Recommencer la boucle
            #continuer = executer_choix(choix)

def menu():
    continuer = True
    while continuer:
        afficher_menu()
        choix = demander_choix()

        if not choix_est_valide(choix):
            print("Choix invalide. Veuillez reessayer.")
            continue

        continuer = executer_choix(choix)

if __name__ == "__main__":
    menu()