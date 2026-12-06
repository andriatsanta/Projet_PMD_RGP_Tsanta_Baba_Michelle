from random import randint


soins = {
    "Trousse de secours": 10,
    "Soins médicaux": 15,
    "Serum-fi": 30
}


armes = {
    "Pistolet à peinture": 2,
    "Paintball": 2,
    "Batte": 3,
    "Bâton de défense": 3,
    "Bombe lacrymogène": 4,
    "Kktov": 5,
    "Grenade d'intervention": 6
}


protections = {
    "Masque": 1,
    "Gants renforcés": 1,
    "Casque anti-émeute": 2,
    "Gilet pare-coups": 2,
    "Gilet pare-balles": 3,
    "Bouclier anti-émeute": 3
}


objets_cles = ["Uniforme", "Talkie-walkie", "Véhicule blindé"]


objets_possibles = ["Trousse de secours", "Soins médicaux", "Batte",
                    "Bombe lacrymogène", "Masque", "Casque anti-émeute"]



def print_inventory(inventory):
    if len(inventory) == 0:
        print("Ton sac est vide")
    else:
        print("Ton sac :")
        i = 0
        while i < len(inventory):
            print(i + 1, "-", inventory[i])
            i = i + 1



def pick_up_items(inventory):
    objet = objets_possibles[randint(0, len(objets_possibles) - 1)]
    inventory.append(objet)
    print("Tu as trouvé :", objet)



def has_item(inventory, objet):
    if objet in inventory:
        return True
    return False



def best_bonus(inventory, table):
    bonus = 0
    i = 0
    while i < len(inventory):
        objet = inventory[i]
        if objet in table and table[objet] > bonus:
            bonus = table[objet]
        i = i + 1
    return bonus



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

#modif zero 