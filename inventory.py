from random import randint

# les objets de soin et combien de PV ils rendent
soins = {
    "Trousse de secours": 10,
    "Soins médicaux": 15,
    "Serum-fi": 30
}

# les objets qu'on peut trouver en ramassant
objets_possibles = ["Trousse de secours", "Soins médicaux", "Serum-fi"]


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


# utiliser un objet du sac : il rend des PV puis il disparaît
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
    mara_hp = mara_hp + soins[objet]
    inventory.remove(objet)
    print("Tu utilises", objet, ": +", soins[objet], "PV. Tu as maintenant", mara_hp, "PV")
    return mara_hp


# pour tester l'inventaire (à enlever quand on reliera tout dans le menu)
sac = ["Trousse de secours"]
print_inventory(sac)
pick_up_items(sac)
print_inventory(sac)
pv = use_item(sac, 20)
print_inventory(sac)
