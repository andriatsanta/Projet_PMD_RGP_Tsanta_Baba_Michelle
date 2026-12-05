def random_number(start,end):
    from random import randint
    T = randint(start,end)
    return T

def burn_trash():
    import score_mara 
    T = (random_number(1,100))
    if T >= 70:
        print("Feu de joie improvisé dans les ordures ! Une odeur douteuse, mais +10 XP bien mérités.")
        score_mara.mara_xp += 10
    else:
        print("Même les sacs poubelle ont gagné le duel : ils sont intacts et toi tu t'es cramé. -10 XP !")
        score_mara.mara_xp -= 10




def burn_cars():
    import score_mara 

    T = (random_number(1,100))
    if T >= 60:
        print("Barbecue géant sur le parking ! Les voitures flambent, ton compteur prend +10 XP.")
        score_mara.mara_xp += 10
    else:
        print("Ta tentative de sabotage tourne mal : tu subis des dégâts de brûlure et perds 10 XP.")
        score_mara.mara_xp -= 10




def create_sign():
    import score_mara 
    print("Pour réussir à créer une pancarte, tu dois choisir la bonne")
    sign = {
        "A" : "Vos réformes de merde, gardez-les pour vos dîners de cons !",
        "B" : "Bande d'enflures, on crève la dalle pendant que vous vous gavez !",
        "C" : "Moins de mépris, plus de justice sociale : on veut vivre, pas survivre !",
        "D" : "Cassez-vous, bande de parasites, la rue n'est pas votre paillasson !"
    }
    for number_affirmation, affirmation in sign.items():
        print(f"{number_affirmation} : {affirmation}")

    answer = input("Quelle pancarte voulez-vous créer?").upper()

    while answer not in sign.keys():
        answer = input().upper()

    if answer == "A" or answer == "B" or answer == "D":
        score_mara.mara_xp -= 10
        print("trop d'insultes sur la pancarte, le message perd en impact ! -10 XP.")
    elif answer == "C":
        score_mara.mara_xp += 10
        print("Pancarte prête et percutante ! Tu gagnes 10 XP pour l'esprit de révolte.")
  



def paint_statue():
    import score_mara 
    T = (random_number(1,100))
    if T >= 60:
        print("La statue porte désormais ta signature colorée ! +10 XP de pur vandalisme artistique.")
        score_mara.mara_xp += 10
    else:
        print("Raté ! tu as raté ton tir et tu t'es mis tâché les chaussures! -5 XP.")
        score_mara.mara_xp -= 5



def create_kktov():
    import score_mara
    print("Pour créer du kktov, tu auras besoin de récipient rempli d'excréments, de l'eau et de ...")
    answer = input("Quel est le dernier ingrédient? Tu as droit à 5 essais.").lower()

    i = 0
    while i < 5 and answer != "urine":
        print("échoué, essaie encore!")
        answer = input().lower()
        i += 1
    if answer == "urine":
        print("Kktov validé ! +10 XP — la machine s'emballe !")
        score_mara.mara_xp += 10
    else:
        print("Raté ! Du kktov plein les bottes... -5 XP !")
        score_mara.mara_xp -= 5



# rally_crowd = rassemblement de foule
def rally_crowd():
    import score_mara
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
    answer = input().upper()

    while answer not in sign.keys():
        answer = input().upper()
    if answer == "C":
            score_mara.mara_xp += 10
            print("C'était la bonne réponse. La foule se range derrière toi ! +10 XP")
    elif answer == "A" or answer == "B":
        print("Le cortège rejette ta prise de position ! Tentative de ralliement échouée ! Tu sors de la zone et perds la partie.")
        score_mara.mara_xp = 0
        score_mara.mara_hp = 0


    
def steal_equipment():
    import score_mara 
    from inventory import soins, armes, protections
    print("Quel type de catégories d'objets veux-tu voler?")
    print("Tu as le choix entre 'soins', 'armes' et 'protections'")

    answer = input().lower()
    
    while answer not in ["soins", "armes", "protections"]:
        print("Tu as mal écrit, réessaie.")
        answer = input().lower()

    if answer == "soins":
        category = soins
    elif answer == "armes":
        category = armes
    else:
        category = protections

    print("Tu as choisi la catégorie :", answer)
    print("Devine un objet dans la catégorie que tu viens de choisir pour le voler")
    object_steal = input().lower()

    i = 0
    while object_steal not in category and i < 5:
        print("Malheureusement, il n'y existe pas dans la catégorie, réessaie !")
        object_steal = input().lower()
        i += 1

    if object_steal in category:
        print(object_steal, "rajouté dans l'inventaire")
        score_mara.mara_xp += 15
        score_mara.inventory.append(object_steal)



def flip_a_coin():
  from random import randint
  result = randint(1,2)
  if result == 1:
      return "pile"
  else:
      return "face"


def assists_medics():
    import score_mara
    
    print("Pour pouvoir aider les médics et obtenir un soin, tu dois passer par un « pile » ou « face ».")
    print("Si le résultat sort pile, tu gagnes +20 xp ; sinon, tu perds 10 xp pour avoir tenté d'aider.")
    result = flip_a_coin()
    if result == "pile":
        score_mara.mara_xp += 20
        print("Félicitations ! C'est pile : tu reçois un soin et gagnes +20 xp.")
        score_mara.inventory.append("compresse")

    else:
        score_mara.mara_xp -= 10
        print("Raté, c'est face ! Pas de chance, tu perds 10 xp.")



def break_elysee_gate():
    import score_mara
    print("Pour franchir la porte de l'Élysée, tu as besoin d'un blindé")
    print("Pour le débloquer, tu dois réussir à obtenir le blindé")
    print("Un tirage aléatoire va déterminer si tu parviens à l'obtenir.")
    T = (random_number(1,100))
    if T >= 85:
        print("Félicitations, tu as réussi à avoir le blindé")
        print("La porte de l'Elysée a été détruite.")
        print("Tu obtiens 50 XP!")
        score_mara.mara_xp += 50
    else:
        print("Dommage tu n'as pas réussi à casser la porte, tu te retrouves avec -30 XP!")
        score_mara.mara_xp -= 30



def open_macron_room():
    print("Dernier mot de passe à trouver ! Si tu connais tes refs TikTok, ça devrait passer : c'est une expression tirée d'une ref de Macron.")
    mdp = input().lower()
    while mdp != "for sure":
        print("fake, fake, fake, retry!")
        mdp = input().lower()
    print("Bravo, vous avez gagné le jeu. Vous avez réussi à voler la perruque de Brigitte Macron!")
