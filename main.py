def start_game():
    print("La partie commence")

def about():
    print("Tu es Mara, tu pars de la place de la République.")
    print("Ton but : arriver jusqu'à la chambre de l'Élysée.")
    print("Si tes PV tombent à 0 ou si ton XP passe en négatif, c'est Game Over.")

def credits():
    print("Jeu fait par : Baba, Tsanta, Michelle")

def login():
    print("Pas encore disponible")

def quit_game():
    print("Au revoir !")


def main_menu():
    choix = ""
    while choix != "5":
        print("===== MENU =====")
        print("1. Commencer le jeu")
        print("2. Infos")
        print("3. Crédits")
        print("4. Login")
        print("5. Quitter")
        choix = input("Ton choix : ")

        if choix == "1":
            start_game()
        elif choix == "2":
            about()
        elif choix == "3":
            credits()
        elif choix == "4":
            login()
        elif choix == "5":
            quit_game()
        else:
            print("Choix invalide")


main_menu()
