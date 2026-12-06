
from score_mara import mara_xp, mara_hp, name, hp_max

current_place = "Place de la République"


carte_paris_manifestation = {
    "Place de la République": ["Bastille", "Nation"],
    "Bastille": ["Place d'Italie", "Hôtel de Ville"],
    "Nation": ["Place de la Bourse", "Châtelet - Les Halles"],
    "Place d'Italie": ["Sénat"],
    "Hôtel de Ville": ["Palais de Justice"],
    "Place de la Bourse": ["Madeleine"],
    "Châtelet - Les Halles": ["Louvre - Rivoli"],
    "Sénat": ["Trocadéro"],
    "Palais de Justice": ["Assemblée Nationale"],
    "Madeleine": ["Place de la Concorde"],
    "Louvre - Rivoli": ["Tuileries"],
    "Trocadéro": ["L'Élysée"],
    "Assemblée Nationale": ["L'Élysée"],
    "Place de la Concorde": ["L'Élysée"],
    "Tuileries": ["L'Élysée"]
}


def update_current_place(new_place):
    global current_place
    current_place = new_place

def print_stats():
    print("Nom :", name)
    print("PV :", mara_hp, "/", hp_max)
    print("mara_xp :", mara_xp)
    print("Lieu : ", current_place)

def game_over():
    print("Game Over !")
    print("Vous avez perdu tous vos PV ou votre XP est passé en négatif.")
    print("Merci d'avoir joué !")

def verify_game_over():
    if mara_hp <= 0 or mara_xp < 0:
        game_over()
        return True
    return False

def movement_player(place):

    print("Vous êtes actuellement à", place)

    if verify_game_over():
        return

    choice = input("Où voulez-vous aller ? ")
 
    if current_place in carte_paris_manifestation:
        if choice in carte_paris_manifestation[current_place]:
            update_current_place(choice)
            print("Vous êtes maintenant à", current_place)

    

            if current_place == "Bastille":
                print("Vous êtes à la Bastille")

            elif current_place == "Nation":
                print("Vous êtes à Nation")

            elif current_place == "Place d'Italie":
                print("Vous êtes à la Place d'Italie")

            elif current_place == "Hôtel de Ville":
                print("Vous êtes à l'Hôtel de Ville")

            elif current_place == "Place de la Bourse":
                print("Vous êtes à la Place de la Bourse")

            elif current_place == "Châtelet - Les Halles":
                print("Vous êtes à Châtelet - Les Halles")

            elif current_place == "Sénat":
                print("Vous êtes au Sénat")

            elif current_place == "Palais de Justice":
                print("Vous êtes au Palais de Justice")

            elif current_place == "Madeleine":
                print("Vous êtes à la Madeleine")

            elif current_place == "Louvre - Rivoli":
                print("Vous êtes au Louvre - Rivoli")

            elif current_place == "Trocadéro":
                print("Vous êtes au Trocadéro")

            elif current_place == "Assemblée Nationale":
                print("Vous êtes à l'Assemblée Nationale")

            elif current_place == "Place de la Concorde":
                print("Vous êtes à la Place de la Concorde")

            elif current_place == "Tuileries":
                print("Vous êtes aux Tuileries")

            elif current_place == "L'Élysée":
                print("Vous êtes à l'Élysée, Bravoo ! Vous avez atteint votre objectif !")

        else:
            print("Vous ne pouvez pas aller à cet endroit depuis", current_place)
    
    if current_place in carte_paris_manifestation:
        print("Les endroits accessibles depuis", current_place, "sont :", carte_paris_manifestation[current_place])
    
    print_stats()

while current_place != "L'Élysée" and mara_hp > 0 and mara_xp >= 0:
    movement_player(current_place)

if current_place == "L'Élysée":
    print("Félicitations ! Vous avez atteint votre objectif et terminé le jeu avec succès !")   

elif mara_hp <= 0 or mara_xp < 0:
    game_over()

#finis 

