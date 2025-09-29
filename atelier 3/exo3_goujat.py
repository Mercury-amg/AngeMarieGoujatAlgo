def places_lettre(ch : str, mot : str) -> list:
    apparition=[]
    if ch not in mot :
        return []
    for i in range(len(mot)):
        if mot[i] == ch:
            apparition.append(i)
    return apparition

print(places_lettre('b','bonjour'))
print(places_lettre('c','bonjour'))
print(places_lettre('o','bonjour'))

def outputStr(mot:str, lpos:list)-> str:
    res=''
    if lpos ==[]:
        return "_ " * len(mot)
    else:
        for i in range (len(mot)):
            if i in lpos :
                res+= mot[i] +' '
            else :
                res+= '_ '
    return res
print (outputStr('chaine', []))
print (outputStr('chaine', [2,4]))
print (outputStr('chaine', [2,4,1]))

import random

def runGame():
    listedemot = [
        "papillon", "ordinateur", "montagne", "chocolat", "bibliothèque",
        "jardin", "musique", "telephone", "aventure", "fromage",
        "voiture", "soleil", "maison", "chien", "livre",
        "école", "plage", "forêt", "pizza", "guitare",
        "étoile", "rivière", "fleur", "train", "couleur",
        "science", "histoire", "sport", "cinema", "famille"
    ]
    
    motchoisis = random.choice(listedemot)
    print(outputStr(motchoisis, []) + "\nVoici le mot à trouver")
    
    erreur = 0
    lettres_trouvees = [] 
    lettres_essayees = []
    emplacementtotal=[]
    
    while erreur < 5:
        if all(lettre in lettres_trouvees for lettre in motchoisis):
            print(" Félicitations ! Vous avez trouvé le mot :", motchoisis)
            break
            
        choixjoueur = str(input('Choisissez une lettre: ')).lower()
        
        if choixjoueur in lettres_essayees:
            print("Vous avez déjà essayé cette lettre !")
            continue
            
        lettres_essayees.append(choixjoueur)
        emplacement = places_lettre(choixjoueur, motchoisis)
        
        if emplacement != []:
            print(f"Bien joué ! La lettre '{choixjoueur}' est aux positions : {emplacement}")
            lettres_trouvees.append(choixjoueur)
            
        else:
            print(f"Dommage ! La lettre '{choixjoueur}' n'est pas dans le mot.")
            erreur += 1
            
        emplacementtotal.extend(emplacement)
        affichagependu = ""
        match erreur:
            case 0:
                affichagependu = ""
            case 1:
                affichagependu = "|------]\n"
            case 2:
                affichagependu = "|------]\n|   O\n"
            case 3:
                affichagependu = "|------]\n|    O\n|    T \n"
            case 4:
                affichagependu = "|------]\n|    O\n|   /T\ \\n"
            case 5:
                affichagependu = "|------]\n|    O\n|   /T\ \\n|______"
                
        print("\n" + affichagependu)
        print("Mot :", outputStr(motchoisis, emplacementtotal))
        print(f"Erreurs : {erreur}/5")
        print(f"Lettres essayées : {', '.join(lettres_essayees)}")
        print(f"Lettres trouvé : {', '.join(lettres_trouvees)}")
        print("-" * 30)
    
    if erreur >= 5:
        print(" Vous avez perdu ! Le mot était :", motchoisis)

runGame()


def build_dict(lst: list) -> dict:
    dictpendu = {}
    longueur_max = max(len(mot) for mot in lst)
    for i in range(1, longueur_max + 1):
        listedemotstrie = []
        for mot in lst:
            if len(mot) == i:
                listedemotstrie.append(mot)
        if listedemotstrie:
            dictpendu[i] = listedemotstrie
    return dictpendu

liste_de_mots = ["ordinateur", "python", "université", "programmation", "étudiant"]

print(build_dict(liste_de_mots))

def choixdumot(dicti:dict)->str:
    tous_les_mots = [mot for liste in dicti.values() for mot in liste]
    if tous_les_mots: 
        mot_choisi = random.choice(tous_les_mots)
    print (mot_choisi)

dictionnairedejeu=build_dict(liste_de_mots)

def select_word(sorted_words:dict)->str :
    choixjoueur=input('quel niveau de difficulte voulez-vous choisir ?' \
    'choix : easy, medium, hard \n ')
    match choixjoueur.lower() :
        case 'easy':
            dict_filtre = {cle: valeur for cle, valeur in sorted_words.items() if cle < 7}
            choixdumot(dict_filtre)
        case 'medium':
            dict_filtre = {cle: valeur for cle, valeur in sorted_words.items() if 6 < cle < 9}
            choixdumot(dict_filtre)
        case 'hard':
            dict_filtre = {cle: valeur for cle, valeur in sorted_words.items() if 8 < cle }
            choixdumot(dict_filtre)

select_word(dictionnairedejeu)