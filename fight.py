from random import randint


# Mara attaque l'ennemi : on enlève des PV à l'ennemi
def attack(enemy_hp):
    damage = randint(3, 6)
    print("Mara attaque et fait", damage, "dégâts")
    enemy_hp = enemy_hp - damage
    return enemy_hp


# L'ennemi attaque Mara : on enlève des PV à Mara
# si Mara se défend, elle prend moitié moins de dégâts
def attack_enemy(mara_hp, defending):
    damage = randint(2, 5)
    if defending == True:
        damage = damage // 2
        print("Mara se protège !")
    print("L'ennemi attaque et fait", damage, "dégâts")
    mara_hp = mara_hp - damage
    return mara_hp


# Mara se soigne : +10 PV, sans dépasser 30
def heal(mara_hp):
    mara_hp = mara_hp + 10
    if mara_hp > 30:
        mara_hp = 30
    print("Mara se soigne, elle a maintenant", mara_hp, "PV")
    return mara_hp


# Mara se défend : elle ne fait rien ce tour mais prendra moins de dégâts
def defend():
    print("Mara se met en défense")
    return True


# Mara fuit le combat
def escape():
    print("Mara prend la fuite !")


# Fin du combat : on dit qui a gagné
def end_fight(mara_hp, enemy_hp):
    if mara_hp <= 0:
        print("Mara est K.O... GAME OVER")
    elif enemy_hp <= 0:
        print("Victoire ! L'ennemi est vaincu")


# Le combat : chacun son tour jusqu'à ce que quelqu'un tombe à 0 PV
def fight():
    mara_hp = 30
    enemy_hp = 15
    choice = ""

    while mara_hp > 0 and enemy_hp > 0 and choice != "4":
        print("===== COMBAT =====")
        print("Mara :", mara_hp, "PV  |  Ennemi :", enemy_hp, "PV")
        print("1. Attaquer")
        print("2. Se soigner")
        print("3. Se défendre")
        print("4. Fuir")
        choice = input("Ton choix : ")

        defending = False

        if choice == "1":
            enemy_hp = attack(enemy_hp)
        elif choice == "2":
            mara_hp = heal(mara_hp)
        elif choice == "3":
            defending = defend()
        elif choice == "4":
            escape()
        else:
            print("Choix invalide")

        # si l'ennemi est encore debout et que Mara n'a pas fui, il attaque
        if enemy_hp > 0 and choice != "4":
            mara_hp = attack_enemy(mara_hp, defending)

    end_fight(mara_hp, enemy_hp)


fight()
