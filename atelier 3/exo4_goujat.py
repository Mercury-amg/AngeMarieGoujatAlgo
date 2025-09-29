def mot_correspond(mot, motif) -> bool:
    if len(mot) != len(motif):
        return False
    for i in range(len(mot)):
        if mot[i] != motif[i] and motif[i] != '.':
            return False
    return True


def presente(lettre, mot):
    if lettre in mot:
        return mot.index(lettre)
    else:
        return -1

def mot_possible(mot, lettres):
    lettres = list(lettres) 
    for lettremot in mot:
        indice = presente(lettremot, lettres)
        if indice == -1:
            return False
        else:
            lettres.pop(indice)  
    return True


print(mot_possible("lapin", "abilnpq")) 
print(mot_possible("cheval", "abilnpq"))  
print(mot_possible("chapeau", "abcehpuv")) 
print(mot_possible("chapeau", "abcehpuva")) 

def mots_Nlettres(lst_mot: list, n: int) -> list:
    list_result = []
    for mot in lst_mot:
        if len(mot) == n:
            list_result.append(mot)
    return list_result

def dictionnaire(fichier: str) -> list:
    list_result = []
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            for ligne in f:
                mot = ligne.strip()  
                if mot: 
                    list_result.append(mot)
    except FileNotFoundError:
        print(f"Fichier {fichier} non trouvé")
    
    return list_result


def mot_optimaux(dico: list, lettres: str) -> list:
    list_result = []
    int_max_length = len(lettres)  
    
    for int_longueur in range(int_max_length, 0, -1):
        list_mots_longueur = mots_Nlettres(dico, int_longueur)
        
        list_mots_possibles = []
        for str_mot in list_mots_longueur:
            if mot_possible(str_mot, lettres):
                list_mots_possibles.append(str_mot)
        
        if list_mots_possibles:
            list_result = list_mots_possibles
            break
    
    return list_result