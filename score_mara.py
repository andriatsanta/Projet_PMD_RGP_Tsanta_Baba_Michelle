mara_xp = 0
mara_hp = 30
name = "Mara"
hp_max = 30
inventory = ["Trousse de secours"]

Allies = {
    "Renfort" : ["Tsanta", "Michelle", "Baba", "Loïc"],
    "Groupes de soutien" : ["CGT", "Gilets jaunes", "Médics"]
}
All_allies = Allies["Renfort"] + Allies["Groupes de soutien"]

def call_allies():
    print("Qui souhaites-tu appeler pour t'aider ?")
    print("Renfort :", Allies["Renfort"])
    print("Groupes de soutien :", Allies["Groupes de soutien"])
    print("Rappel : La limite d'invocation est de 1 par niveau")

    choice = input("Choisis ton allié :")
    while choice not in All_allies:
        print("Choix invalide, réessaie.")
        choice = input("Choisis ton allié :")

    print("Tu as appelé",choice)
    return choice

call_allies()

