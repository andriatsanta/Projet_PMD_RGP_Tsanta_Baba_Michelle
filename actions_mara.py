def random_number(start,end):
    from random import randint
    T = randint(start,end)
    return T

def burn_trash():
    from score_mara import mara_xp
    T = (random_number(1,100))
    if T >= 70:
        print("Feu de joie improvisé dans les ordures ! Une odeur douteuse, mais +10 XP bien mérités.")
        mara_xp += 10
    else:
        print("Même les sacs poubelle ont gagné le duel : ils sont intacts et toi tu t'es cramé. -10 XP !")
        mara_xp -= 10


def burn_cars():
    from score_mara import mara_xp
    T = (random_number(1,100))
    if T >= 60:
        print("Barbecue géant sur le parking ! Les voitures flambent, ton compteur prend +10 XP.")
        mara_xp += 10
    else:
        print("Ta tentative de sabotage tourne mal : tu subis des dégâts de brûlure et perds 10 XP.")
        mara_xp -= 10


def create_sign():
    from score_mara import mara_xp
    print("Pour réussir à créer une pancarte, tu dois choisir la bonne")
    sign = {
        "A" : "Vos réformes de merde, gardez-les pour vos dîners de cons !",
        "B" : "Bande d'enflures, on crève la dalle pendant que vous vous gavez !",
        "C" : "Moins de mépris, plus de justice sociale : on veut vivre, pas survivre !",
        "D" : "Cassez-vous, bande de parasites, la rue n'est pas votre paillasson !"
    }
    print(sign)

    answer = input("Quelle pancarte voulez-vous créer?")

    while answer not in sign.keys():
        answer = input()

    if answer == "A" or answer == "B" or answer == "D":
        mara_xp += 10
        print("trop d'insultes sur la pancarte, le message perd en impact ! -10 XP.")
    elif answer == "C":
        mara_xp -= 10
        print("Pancarte prête et percutante ! Tu gagnes 10 XP pour l'esprit de révolte.")
    return



def paint_statue():
    from score_mara import mara_xp
    T = (random_number(1,100))
    if T >= 60:
        print("La statue porte désormais ta signature colorée ! +10 XP de pur vandalisme artistique.")
        mara_xp += 10
    else:
        print("Raté ! Les poubelles n'ont pas pris feu, mais toi oui... un petit peu. -5 XP.")
        mara_xp -= 5


def create_kktov():
    from score_mara import mara_xp
    print("Pour créer du kktov, tu auras besoin de récipient rempli d'excréments, de l'eau et de ...")
    answer = input("Quel est le dernier ingrédient? Tu as droit à 5 essais.").lower()

    i = 0
    while i < 5 and answer != "urine":
        print("échoué, essaie encore!")
        answer = input().lower()
        i += 1
    if answer == "urine":
        print("Kktov validé ! +10 XP — la machine s'emballe !")
        mara_xp += 10
    else:
        print("Raté ! Du kktov plein les bottes... -5 XP !")
        mara_xp -= 5
    return mara_xp

# rally_crowd = rassemblement de foule
def rally_crowd():
    from score_mara import mara_xp
    from score_mara import mara_hp
    print("La foule attend tes prises de position.")
    print("Réponds juste aux propositions pour la rallier à ta cause.")
    print("Mais gare à toi : un faux pas sur une revendication majeure brisera sa confiance et mettra fin à ta tentative.")
    
    print("orientation, sélection et places à l'université")
    sign = {
        "A" : "La sélection stricte et les places limitées sont nécessaires pour garder un bon niveau dans l'enseignement supérieur",
        "B" : "Il faut ouvrir plus de places à l'université et revoir l'orientation pour que les jeunes ne restent pas bloqués dans l'attente ou l'impasse",
        "C" : "L'orientation est parfois stressante, mais le système actuel fonctionne globalement et n'a pas besoin de grands changements",
    }
    print(sign)
    answer = input()

    while answer not in sign.keys():
        answer = input()
    if answer == "C":
            mara_xp += 10
            print("C'était la bonne réponse. La foule se range derrière toi ! +10 XP")
    elif answer == "A" or answer == "B":
        print("Le cortège rejette ta prise de position ! Tentative de ralliement échouée ! Tu sors de la zone et perds la partie.")
        mara_xp = 0
        mara_hp = 0
    return

    
def steal_equipment():
    equipement = {
        "armes" : ["matraque", "lanceur de grenade", "bombe lacrymogène", "taser", "pistolet"],
        "protection" : ["bouclier", "protège nuque", "bottes", "imperméable(kktov)", "masque", "gilet par balle"],
        "engins lourds" : ["canons à eau", "blindé", "char de combat" ]
    }
    # faire deviner certains mots d'une catégorie'

    print("Vol réussi, + 15 XP")
    mara_xp += 15

def assists_medics():
    #pile ou face
    pass

def break_elysee_gate():
    mot de passe chiffré

def open_macron_room():
    definir mot de passe
    " for sure"
