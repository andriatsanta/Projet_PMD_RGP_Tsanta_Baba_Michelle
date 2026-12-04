from random import randint

# fonction du combat
def fight():
    mara_hp = 30
    enemy_hp = 15
    choice = ""

    while mara_hp > 0 and enemy_hp > 0 and choice != "4":
        print("Mara :", mara_hp, "PV | Ennemi :", enemy_hp, "PV")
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
            print("L'ennemi fait", enemy_damage, "dégâts")

    if mara_hp <= 0:
        print("GAME OVER")
    elif enemy_hp <= 0:
        print("Victoire !")


fight()
