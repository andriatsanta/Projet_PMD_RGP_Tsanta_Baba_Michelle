# Les mini-jeux
# Chaque mini-jeu renvoie True si c'est réussi, False si c'est raté

from random import randint


# A. Tirage au hasard entre 1 et 100
# réussi si le nombre tiré est plus grand ou égal au seuil
# utilisé pour : brûler les poubelles, brûler les voitures, mouvement en masse
def risk_roll(threshold):
    number = randint(1, 100)
    print("Tirage :", number, "(il faut au moins", threshold, ")")
    if number >= threshold:
        print("Réussi !")
        return True
    else:
        print("Raté...")
        return False


# B. Quiz : une question avec plusieurs réponses possibles
# good_answer = le numéro de la bonne réponse (1, 2, 3...)
# utilisé pour : pancartes, rallier la foule, se fondre dans la masse
def quiz(question, choices, good_answer):
    print(question)
    i = 0
    while i < len(choices):
        print(i + 1, "-", choices[i])
        i = i + 1
    answer = int(input("Ta réponse : "))
    if answer == good_answer:
        print("Bonne réponse !")
        return True
    else:
        print("Mauvaise réponse...")
        return False


# C. Mémoire de couleurs : le jeu montre une suite de couleurs,
# le joueur doit la retaper dans le bon ordre
# utilisé pour : peindre la statue
def color_memory(length):
    colors = ["rouge", "jaune", "bleu", "vert"]

    # on fabrique la suite au hasard
    sequence = []
    i = 0
    while i < length:
        sequence.append(colors[randint(0, 3)])
        i = i + 1

    print("Retiens bien cette suite :")
    print(sequence)
    input("Appuie sur Entrée quand tu es prêt...")
    # on saute plein de lignes pour cacher la suite
    j = 0
    while j < 30:
        print()
        j = j + 1

    # le joueur retape les couleurs une par une
    i = 0
    while i < length:
        answer = input("Couleur numéro " + str(i + 1) + " : ")
        if answer != sequence[i]:
            print("Raté, c'était :", sequence)
            return False
        i = i + 1

    print("Bravo, tu as tout retenu !")
    return True


# D. Recette : choisir les bons éléments dans le bon ordre
# items = tous les éléments proposés
# good_order = les bons éléments, dans le bon ordre
# utilisé pour : créer du kktov, aider les medics
def recipe(items, good_order):
    print("Choisis les éléments dans le bon ordre :")
    step = 0
    while step < len(good_order):
        i = 0
        while i < len(items):
            print(i + 1, "-", items[i])
            i = i + 1
        choice = int(input("Étape " + str(step + 1) + " : "))
        if items[choice - 1] != good_order[step]:
            print("Mauvais choix...")
            return False
        step = step + 1

    print("Recette réussie !")
    return True


# E. Infiltration : plusieurs étapes, il faut faire le bon choix à chaque étape
# steps = une liste d'étapes, chaque étape = [question, choix, bonne réponse]
# on réutilise le quiz pour chaque étape
# utilisé pour : voler du matériel, voler le blindé
def infiltration(steps):
    i = 0
    while i < len(steps):
        print("--- Étape", i + 1, "---")
        step = steps[i]
        if quiz(step[0], step[1], step[2]) == False:
            print("Alerte ! Tu t'es fait repérer.")
            return False
        i = i + 1

    print("Infiltration réussie !")
    return True


# F. Coordination des alliés : placer chaque groupe au bon poste
# CGT -> première ligne, Gilets jaunes -> flancs, Medics -> soutien
# utilisé pour : émeute en groupe, barrages
def allies_coordination():
    groups = ["CGT", "Gilets jaunes", "Medics"]
    posts = ["Première ligne", "Sur les flancs", "En soutien"]
    good_posts = [1, 2, 3]   # le bon poste pour chaque groupe

    i = 0
    while i < len(groups):
        print("Où places-tu :", groups[i], "?")
        j = 0
        while j < len(posts):
            print(j + 1, "-", posts[j])
            j = j + 1
        answer = int(input("Ton choix : "))
        if answer != good_posts[i]:
            print("Mauvaise organisation, le cortège se disperse...")
            return False
        i = i + 1

    print("Le cortège est bien organisé !")
    return True


# G. Morpion 3x3 contre l'ordinateur
# le joueur joue X, l'ordinateur joue O
# utilisé pour : percer les boucliers des CRS, la BRAV-M, les gardes du palais

# affiche la grille
def show_grid(grid):
    print(grid[0], "|", grid[1], "|", grid[2])
    print("---------")
    print(grid[3], "|", grid[4], "|", grid[5])
    print("---------")
    print(grid[6], "|", grid[7], "|", grid[8])

# regarde si un signe (X ou O) a aligné 3 cases
def check_win(grid, sign):
    lines = [[0, 1, 2], [3, 4, 5], [6, 7, 8],
             [0, 3, 6], [1, 4, 7], [2, 5, 8],
             [0, 4, 8], [2, 4, 6]]
    i = 0
    while i < len(lines):
        a = lines[i][0]
        b = lines[i][1]
        c = lines[i][2]
        if grid[a] == sign and grid[b] == sign and grid[c] == sign:
            return True
        i = i + 1
    return False

def tic_tac_toe():
    grid = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    turn = 0

    while turn < 9:
        show_grid(grid)

        # tour du joueur
        case = int(input("Choisis une case (1 à 9) : ")) - 1
        while grid[case] == "X" or grid[case] == "O":
            case = int(input("Case déjà prise, choisis-en une autre : ")) - 1
        grid[case] = "X"
        turn = turn + 1
        if check_win(grid, "X"):
            show_grid(grid)
            print("Tu as gagné le morpion !")
            return True

        # tour de l'ordinateur (s'il reste une case) : une case libre au hasard
        if turn < 9:
            case = randint(0, 8)
            while grid[case] == "X" or grid[case] == "O":
                case = randint(0, 8)
            grid[case] = "O"
            turn = turn + 1
            print("L'ordinateur joue la case", case + 1)
            if check_win(grid, "O"):
                show_grid(grid)
                print("L'ordinateur a gagné...")
                return False

    # match nul : on rejoue
    show_grid(grid)
    print("Match nul, on rejoue !")
    return tic_tac_toe()


# ---- Pour tester un mini-jeu : enlève le # devant la ligne
# print(risk_roll(50))
# print(quiz("Quel slogan pour ta pancarte ?", ["Un slogan simple", "Une injure"], 1))
# print(color_memory(3))
# print(recipe(["Élément A", "Élément B", "Élément C"], ["Élément B", "Élément A"]))
# print(infiltration([["Que fais-tu d'abord ?", ["Observer la ronde", "Foncer"], 1], ["Et ensuite ?", ["Brouiller la radio", "Crier"], 1]]))
# print(allies_coordination())
# print(tic_tac_toe())
