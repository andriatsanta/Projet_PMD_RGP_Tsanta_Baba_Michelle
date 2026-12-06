from random import randint
from inventory import use_item, best_bonus, armes, protections

# les PV de chaque ennemi
HP_enemies = {
    "Agent municipal": 12,
    "Policier national": 18,
    "CRS": 22,
    "Voltigeur BRAV-M": 20,
    "Militaire": 28,
    "Garde du palais": 30,
    "BRONTIS": 60
}

# l'XP que rapporte chaque ennemi quand on le bat (valeurs du Google Doc)
XP_enemies = {
    "Agent municipal": 20,
    "Policier national": 30,
    "CRS": 40,
    "Voltigeur BRAV-M": 50,
    "Militaire": 80,
    "Garde du palais": 80,
    "BRONTIS": 150
}


# Mara attaque : on enlève des PV à l'ennemi (+ bonus de sa meilleure arme)
# renvoie les nouveaux PV de l'ennemi
def attack(enemy_hp, inventory):
    damage = randint(3, 6) + best_bonus(inventory, armes)
    print("Tu fais", damage, "dégâts")
    enemy_hp = enemy_hp - damage
    return enemy_hp


# l'ennemi attaque : on enlève des PV à Mara (- bonus de sa meilleure protection)
# si Mara se défend, elle ne prend qu'1 dégât
# renvoie les nouveaux PV de Mara
def enemy_attack(enemy_name, mara_hp, inventory, defending):
    damage = randint(2, 5) - best_bonus(inventory, protections)
    if damage < 1:
        damage = 1
    if defending == True:
        damage = 1
    print(enemy_name, "fait", damage, "dégâts")
    mara_hp = mara_hp - damage
    return mara_hp


# Mara se défend
def defend():
    print("Tu te défends")
    return True


# Mara fuit
def escape():
    print("Tu fuis !")


# fin du combat : on dit qui a gagné
def end_fight(enemy_name, mara_hp, enemy_hp):
    if mara_hp <= 0:
        print("GAME OVER")
    elif enemy_hp <= 0:
        print("Victoire ! Tu as battu", enemy_name)
        print("Tu gagnes", XP_enemies[enemy_name], "XP")


# le combat complet : il utilise toutes les fonctions du dessus
def fight(enemy_name):
    import score_mara
    mara_hp = score_mara.mara_hp
    inventory = score_mara.inventory
    enemy_hp = HP_enemies[enemy_name]
    choice = ""

    print("Un", enemy_name, "te barre la route !")

    while mara_hp > 0 and enemy_hp > 0 and choice != "4":
        print("Mara :", mara_hp, "PV |", enemy_name, ":", enemy_hp, "PV")
        print("1. Attaquer  2. Utiliser un objet  3. Se défendre  4. Fuir")
        choice = input("Ton choix : ")

        defending = False

        if choice == "1":
            enemy_hp = attack(enemy_hp, inventory)
        elif choice == "2":
            mara_hp = use_item(inventory, mara_hp)
        elif choice == "3":
            defending = defend()
        elif choice == "4":
            escape()
        else:
            print("Choix invalide")

        if enemy_hp > 0 and choice != "4":
            mara_hp = enemy_attack(enemy_name, mara_hp, inventory, defending)

    end_fight(enemy_name, mara_hp, enemy_hp)

    # on enregistre les PV de Mara et l'XP gagnée dans score_mara
    score_mara.mara_hp = mara_hp
    if enemy_hp <= 0:
        score_mara.mara_xp += XP_enemies[enemy_name]


# un combat pour chaque unité de police (à appeler dans les niveaux)
def fight_agent_municipal():
    fight("Agent municipal")

def fight_policier_national():
    fight("Policier national")

def fight_crs():
    fight("CRS")

def fight_brav_m():
    fight("Voltigeur BRAV-M")

def fight_militaire():
    fight("Militaire")

def fight_garde_palais():
    fight("Garde du palais")

def fight_brontis():
    fight("BRONTIS")


# pour tester le combat : enlève le # devant la ligne
# fight_agent_municipal()
