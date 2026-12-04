def random_number(start,end):
    from random import randint
    T = randint(start,end)
    return T

def burn_trash():
    from score_player import player_xp
    T = (random_number(1,100))
    if T >= 70:
        print("Feu de joie improvisé dans les ordures ! Une odeur douteuse, mais +10 XP bien mérités.")
        player_xp += 10
    else:
        print("Même les sacs-poubelle ont gagné le duel : ils sont intacts et toi tu t'es cramé. -10 XP !")
        player_xp -= 10


def burn_cars():
    from score_player import player_xp
    T = (random_number(1,100))
    if T >= 60:
        print("Barbecue géant sur le parking ! Les voitures flambent, ton compteur prend +10 XP.")
        player_xp += 10
    else:
        print("Ta tentative de sabotage tourne mal : tu subis des dégâts de brûlure et perds 10 XP.")
        player_xp -= 10


def create_sign():
    from score_player import player_xp
    sign = {
        "A" : "Vos réformes de merde, gardez-les pour vos dîners de cons !",
        "B" : "Bande d'enflures, on crève la dalle pendant que vous vous gavez !",
        "C" : "Moins de mépris, plus de justice sociale : on veut vivre, pas survivre !",
        "D" : "Cassez-vous, bande de parasites, la rue n'est pas votre paillasson !"
    }
    print("Pour réussir à créer une pancarte, tu dois choisir la bonne")
    print(sign)
    answer = input("Quelle pancarte voulez-vous créer?")

    while answer not in sign.keys():
        answer = input()

    if answer == "A" or answer == "B" or answer == "D":
        player_xp += 10
        print("rop d'insultes sur la pancarte, le message perd en impact ! -10 XP.")
    elif answer == "C":
        player_xp -= 10
        print("Pancarte prête et percutante ! Tu gagnes 10 XP pour l'esprit de révolte.")
    return



def paint_statue():
    from score_player import player_xp
    T = (random_number(1,100))
    if T >= 60:
        print("La statue porte désormais ta signature colorée ! +10 XP de pur vandalisme artistique.")
        player_xp += 10
    else:
        print("Raté ! Les poubelles n'ont pas pris feu, mais toi oui... un petit peu. -5 XP.")
        player_xp -= 5


def create_kktov():
    from score_player import player_xp
    print("Pour créer du kktov, tu auras besoin de récipient rempli d'excréments, de l'eau et de ...")
    answer = input("Quel est le dernier ingrédient? Tu as droit à 5 essais.").lower()

    i = 0
    while i < 5 and answer != "urine":
        print("échoué, essaie encore!")
        answer = input().lower()
        i += 1
    if answer == "urine":
        print("Kktov validé ! +10 XP — la machine s'emballe !")
        player_xp += 10
    else:
        print("Raté ! Du kktov plein les bottes... -5 XP !")
        player_xp -= 5
    return player_xp

# rally_crowd = rassemblement de foule
def rally_crowd():
    from score_player import player_xp
    from score_player import player_hp
    
    print("La foule se range derrière toi ! +10 XP")
    player_xp += 10
    print("Tentative de ralliement échouée ! Tu sors de la zone et perds la partie.")
    player_xp = 0
    player_hp = 0


rally_crowd()
    
def steal_equipment():
    pass
def steal_armored_vehicule():
    pass
def assists_medics():
    pass
def break_elysee_gate():
    pass
def blend_into_crowd():
    pass

