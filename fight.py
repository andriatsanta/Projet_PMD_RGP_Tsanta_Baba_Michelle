from random import randint

# les ennemis et leurs PV
ennemis = {
    "Agent municipal": 12,
    "Policier national": 18,
    "CRS": 22,
    "Voltigeur BRAV-M": 20,
    "Militaire": 28,
    "Garde du palais": 30,
    "PROST": 40,
    "BRONTIS": 60
}


# fonction du combat
def fight(enemy_name):
    from score_mara import mara_hp
    enemy_hp = ennemis[enemy_name]
    choice = ""

    print("Un", enemy_name, "te barre la route !")

    while mara_hp > 0 and enemy_hp > 0 and choice != "4":
        print("Mara :", mara_hp, "PV |", enemy_name, ":", enemy_hp, "PV")
        print("1. Attaquer  2. Se soigner  3. Se défendre  4. Fuir")
        choice = input("Ton choix : ")

        enemy_damage = randint(2, 5)

        if choice == "1":
            damage = randint(3, 6)
            enemy_hp = enemy_hp - damage
            print("Tu fais", damage, "dégâts")
        elif choice == "2":
            mara_hp = mara_hp + 10
            print("Tu te soignes")
        elif choice == "3":
            enemy_damage = 1
            print("Tu te défends")
        elif choice == "4":
            print("Tu fuis !")

        if enemy_hp > 0 and choice != "4":
            mara_hp = mara_hp - enemy_damage
            print(enemy_name, "fait", enemy_damage, "dégâts")

    if mara_hp <= 0:
        print("GAME OVER")
    elif enemy_hp <= 0:
        print("Victoire ! Tu as battu", enemy_name)


# pour tester le combat (à enlever quand on reliera tout dans le menu)
fight("Agent municipal")
