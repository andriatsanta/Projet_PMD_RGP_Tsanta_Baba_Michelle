def main_menu():

   
    "menu" = { 
    "1" : "Commencer",
    "2": "Quitter",
    "3": "Les infos",
    "4": "Les crédits" 
    }

menu_actif = True

while menu_actif:
  print("Menu principal :")
  for key, value in main_menu.items():
    print(f"{key}. {value}")

  
user_choice = input("Que voulez-vous faire ?").lower()

if user_choice == "1":
  print("Le jeu commence")
elif user_choice == "2":
  print("Game Over !")
elif user_choice == "3":
  print("Tu t'appelles Mara et tu commences à la Place de la République (Niveau 1, 3 HP, 0 XP, trousse de secours vide)")
  print("Ton but est de rejoindre le palais de l'Élysée pour prendre la perruque de Brigitte Macron")
  print("Tu peux te déplacer dans Paris en choisissant les lieux disponibles sur la carte. Tu peux aussi créer des pancartes, peindre des statues, voler des objets, bruler des poubelles,créer du kktov pour gagner de l'XP.")
  print("Il y a 6 niveaux à franchir pour atteindre l'Élysée. Chaque niveau a un objectif d'XP à atteindre et un lieu à rejoindre pour passer au niveau suivant.")
  print("Mais attention, si tu perds tous tes mara_hp, si ton mara_xp passe en négatif, si t'as pas atteint l'objectif d'XP, si tu sors de la zone ou si tu te fais arrêter par la police, c'est Game Over !")
  print("Tu peux rajouter des alliés et des soutiens pour t'aider dans ta quête, tu peux les appeler pour t'aider à franchir les obstacles et à atteindre ton objectif")
  print("Bonne chance, Mara !")
elif user_choice == "4":
  print("Crédits : Michelle Marie Anna NGOM, Baba YATTASSAYE, Tsanta ANDRIAMBELONA")
else:
  print("Choix non valide, veuillez réessayer.")
  main_menu()

main_menu()


from actions_mara import assists_medics, burn_cars, burn_trash, create_kktov, create_sign, paint_statue, rally_crowd, steal_equipment, break_elysee_gate
from actions_mara import open_macron_room
from actions_mara import rally_crowd
from score_mara import mara_hp, mara_xp, hp_max
from movement_player import current_place, game_over, movement_player, print_stats, verify_game_over
import score_mara

def start_game():
    score_mara.mara_hp = 3
    score_mara.mara_xp = 0
    score_mara.mara_hp_max = 3
    niveau_1()
   

def niveau_1():
    print("Niveau 1 : Place de la République")

    
    if score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
       print("L'objectif du niveau 1 est d'obtenir 50 XP et de rejoindre Bastille ou Nation pour passer au niveau 2.")
       

       while score_mara.mara_xp < 50 and score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
           if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
               print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
               game_over()
               return
           print_stats()
           print("Actions disponibles : ")
           print("1. Peindre une statue")
           print("2. Bruler une poubelle")
           print("3. Créer du kktov")
           print("4. Se ralier à la foule")

           action_choice = input("Choisis une action (1-4) : ").lower()

           if action_choice == "1":
                paint_statue()
           elif action_choice == "2":
                burn_trash()
           elif action_choice == "3":
                create_kktov()
           elif action_choice == "4":
                rally_crowd()
           else:
                print("Choix non valide, veuillez réessayer.")

       if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
        print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
        game_over()
        return
       
       print("Félicitations ! Tu as atteint 50 XP et tu peux maintenant passer au niveau 2.")
       movement_player(current_place)
    else:
       game_over()
       return  

def niveau_2():

    if score_mara.mara_hp > 0 and score_mara.mara_xp >= 50:
       
     
       print("Danse de victoire ! Tu as réussi à obtenir 50 XP.")
       print("Niveau 2 : Bastille ou Nation")
       movement_player(current_place)
       print("Tu es maintenant à", current_place)
       print("Objectif du niveau 2 : atteindre 100 XP pour passer au niveau 3.")

       while score_mara.mara_xp < 100 and score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
           if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
               print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
               game_over()
               return


           print_stats()
           
           print("Actions disponibles : ")
           print("1. Combattre la police municipale")
           print("2. Fuir la police municipale")
           print("3. Se ralier à la foule")
           print("4. Créer une pancarte")

           action_choice = input("Choisis une action (1-4) : ").lower()
           if action_choice == "1":
                pass
           elif action_choice == "2":
                pass
           elif action_choice == "3":
                rally_crowd()
           elif action_choice == "4":
                create_sign()
           else:
                print("Choix non valide, veuillez réessayer.")

       if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
        print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
        game_over()
        return
       
       print("Félicitations ! Tu as atteint 100 XP et tu peux maintenant passer au niveau 3.")
       movement_player(current_place)
    else:
       game_over()
       return  
                         
def niveau_3():
    if score_mara.mara_hp > 0 and score_mara.mara_xp >= 100:

        print("Danse de victoire ! Tu as réussi à obtenir 100 XP.")
        print("Niveau 3 : Place d'Italie, Hôtel de Ville, Place de la Bourse ou Châtelet - Les Halles")
        movement_player(current_place)
        print("Tu es maintenant à", current_place)
        print("Objectif du niveau 3 : atteindre 200 XP pour passer au niveau 4.")

        while score_mara.mara_xp < 200 and score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
            if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
                print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
                game_over()
                return

            print_stats()
            print("Actions disponibles : ")
            print("1. Combattre Police Nationale et CRS")
            print("2. Aider les médics")
            print("3. Émeutes en groupes et barrages")
    

            action_choice = input("Choisis une action (1-3) : ")
            if action_choice == "1":
                pass
            elif action_choice == "2":
                assists_medics()
            elif action_choice == "3":
                rally_crowd()
            else:
                print("Choix non valide, veuillez réessayer.")

        if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
            print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
            game_over()
            return
        print("Félicitations ! Tu as atteint 200 XP et tu peux maintenant passer au niveau 4.")
        movement_player(current_place)
    else:
        game_over()
        return

def niveau_4():
    if score_mara.mara_hp > 0 and score_mara.mara_xp >= 200:
         
        print("Danse de victoire ! Tu as réussi à obtenir 200 XP.")
        print("Niveau 4 : Sénat, Palais de Justice, Madeleine ou Louvre-Rivoli")
        movement_player(current_place)
        print("Tu es maintenant à", current_place)
        print("Objectif du niveau 4 : atteindre 300 XP pour passer au niveau 5.")
       
        while score_mara.mara_xp < 300 and score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
            if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
                print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
                game_over()
                return
 
            print_stats()
            print("Actions disponibles : ")
            print("1. Combattre la Brav M")
            print("2. Voler un vehicule blindé ou de l'équipement")
            print("3. Bruler des voitures")
            print("4. Se fondre dans la masse")

            action_choice = input("Choisis une action (1-4) : ")
            if action_choice == "1":
                pass
            elif action_choice == "2":
                steal_equipment()
            elif action_choice == "3":
                burn_cars()
            elif action_choice == "4":
                rally_crowd()
            else:
                print("Choix non valide, veuillez réessayer.")
        if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
            print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
            game_over()
            return
        print("Félicitations ! Tu as atteint 300 XP et tu peux maintenant passer au niveau 5.")
        movement_player(current_place)
    else:
        game_over()
        return

def niveau_5():
    if score_mara.mara_hp > 0 and score_mara.mara_xp >= 300:
        print("Danse de victoire ! Tu as réussi à obtenir 300 XP.")
        print("Niveau 5 : Trocadero, Assemblée Nationale, Place de la Concorde ou Tuileries.")
        movement_player(current_place)
        print("Tu es maintenant à", current_place)
        print("Objectif du niveau 5 : atteindre 400 XP pour passer au niveau 6.")

        while score_mara.mara_xp < 400 and score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
            if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
                print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
                game_over()
                return

            print_stats()
            print("Actions disponibles : ")
            print("1. Combattre les Militaires")
            print("2. Voler un vehicule blindé ou de l'équipement")
            print("3. Bruler des voitures")
            print("4. Aider les médics")

            action_choice = input("Choisis une action (1-4) : ")
            if action_choice == "1":
                pass
            elif action_choice == "2":
                steal_equipment()
            elif action_choice == "3":
                burn_cars()
            elif action_choice == "4":
                assists_medics()
            else:
                print("Choix non valide, veuillez réessayer.")
        if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
            print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
            game_over()
            return
        print("Félicitations ! Tu as atteint 400 XP et tu peux maintenant passer au niveau 6.")
        movement_player(current_place)
    else:
        game_over()
        return
    
def niveau_6():
    if score_mara.mara_hp > 0 and score_mara.mara_xp >= 400:
        print("Danse de victoire ! Tu as réussi à obtenir 400 XP.")
        print("Niveau 6 : L'Élysée")
        print("Objectif du niveau 6 : atteindre 500 XP et récuperer la perruque de Brigitte Macron.")

        while score_mara.mara_xp < 500 and score_mara.mara_hp > 0 and score_mara.mara_xp >= 0:
            if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
                print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
                game_over()
                return

            print_stats()
            print("Actions disponibles : ")
            print("1. Casser la porte de l'Élysée")
            print("2. Affronter les Brontis")
            print("3. Rentrer dans la chambre de Macron")

            action_choice = input("Choisis une action (1-3) : ")
            if action_choice == "1":
                break_elysee_gate()
            elif action_choice == "2":
                pass
            elif action_choice == "3":
                open_macron_room()
            else:
                print("Choix non valide, veuillez réessayer.")

        if score_mara.mara_hp <= 0 or score_mara.mara_xp < 0:
            print("Game Over ! Tu as perdu (mara_hp <= 0, mara_xp < 0, hors zone ou arrestation)")
            game_over()
            return
        
        print("Félicitations ! Tu as atteint 500 XP, tu as finis le jeu ! BRAVOOOOOOOOO.")
        movement_player(current_place)
    else:
        game_over()
        return
