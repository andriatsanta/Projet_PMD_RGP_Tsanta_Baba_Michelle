from random import randint

# les soins : combien de PV ils rendent
soins = {
    "trousse de secours": 10,
    "bandage": 5,
    "pansement": 5,
    "compresse": 10,
    "antidote": 15,
    "sérum fy": 30
}

# les armes : combien de dégâts en plus quand Mara attaque
armes = {
    "matraque": 3,
    "taser": 4,
    "bombe lacrymogène": 4,
    "pistolet": 5,
    "kktov": 5,
    "lanceur de grenade": 6
}

# les protections : combien de dégâts en moins quand l'ennemi attaque
protections = {
    "bottes": 1,
    "masque": 1,
    "protège nuque": 1,
    "imperméable(kktov)": 2,
    "gilet par balle": 3,
    "bouclier": 3
}

# les objets clés : ils servent à débloquer des actions
objets_cles = ["uniforme", "talkie-walkie", "canons à eau", "blindé", "char de combat"]

# les objets qu'on peut trouver en ramassant
objets_possibles = ["trousse de secours", "bandage", "compresse",
                    "matraque", "bombe lacrymogène", "masque", "bottes"]


# afficher le sac de Mara
def print_inventory(inventory):
    if len(inventory) == 0:
        print("Ton sac est vide")
    else:
        print("Ton sac :")
        i = 0
        while i < len(inventory):
            print(i + 1, "-", inventory[i])
            i = i + 1


# ramasser un objet au hasard et le mettre dans le sac
def pick_up_items(inventory):
    objet = objets_possibles[randint(0, len(objets_possibles) - 1)]
    inventory.append(objet)
    print("Tu as trouvé :", objet)


# savoir si Mara a un objet dans son sac (ex : l'uniforme)
def has_item(inventory, objet):
    if objet in inventory:
        return True
    return False


# trouver le plus gros bonus parmi les objets du sac
# (sert pour la meilleure arme et la meilleure protection)
def best_bonus(inventory, table):
    bonus = 0
    i = 0
    while i < len(inventory):
        objet = inventory[i]
        if objet in table and table[objet] > bonus:
            bonus = table[objet]
        i = i + 1
    return bonus


# utiliser un objet de soin : il rend des PV puis il disparaît
# renvoie les nouveaux PV de Mara
def use_item(inventory, mara_hp):
    if len(inventory) == 0:
        print("Ton sac est vide, tu ne peux rien utiliser")
        return mara_hp

    print_inventory(inventory)
    print("0 - Revenir en arrière")
    choice = int(input("Quel objet veux-tu utiliser ? "))

    while choice < 0 or choice > len(inventory):
        choice = int(input("Ce numéro n'existe pas, choisis encore : "))

    if choice == 0:
        print("Tu refermes ton sac")
        return mara_hp

    objet = inventory[choice - 1]

    if objet in soins:
        mara_hp = mara_hp + soins[objet]
        if mara_hp > 30:
            mara_hp = 30
        inventory.remove(objet)
        print("Tu utilises", objet, ". Tu as maintenant", mara_hp, "PV")
    elif objet in armes:
        print(objet, "est une arme : elle sert toute seule quand tu attaques")
    elif objet in protections:
        print(objet, "est une protection : elle te protège toute seule")
    else:
        print(objet, "est un objet clé : il sert pour certaines actions")

    return mara_hp
