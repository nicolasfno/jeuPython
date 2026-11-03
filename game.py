#   gestion de la partie et des combats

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

        
