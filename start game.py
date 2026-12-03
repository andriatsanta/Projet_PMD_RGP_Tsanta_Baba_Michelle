def start_game():
    print("Le jeu commence")
def quit_game():
    print("Le jeu est terminé")
def about():
    print("tu t'appelles Mara et tu te situes à la Place de la République")
    print("Ton but est d'aller prendre un café à l'Elysée")
    print("Quand ton hp est à 0 et que ton xp est au négatif, game over")

# sauvegarde de la progression du joueur
def login():
    print("pas encore disponible")
def credits():
    print(["Michelle NGOM", "Baba YATTASSAYE", "Tsanta ANDRIAMBELONA"])

def main_menu():
    print("1. Start game")
    print("2. Quit game")
    print("3. About")
    print("4. Login")
    print("5. Credits") 
    choice = int(input("Que Voulez vous faire??"))


    if choice == 1:
        start_game()
    elif choice == 2:
        quit_game()
    elif choice == 3:
        about()
    elif choice == 4:
        login()
    elif choice == 5:
        credits()
    else:
        print("choice invalide")
        main_menu()


main_menu()