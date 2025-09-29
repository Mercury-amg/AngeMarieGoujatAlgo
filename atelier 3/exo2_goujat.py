def mots_Nlettres(lst_mot: list, n:list) ->list :
    listenlettres=[]
    for eltm in lst_mot:
        if len(eltm) == n:
            listenlettres.append(eltm)
    return listenlettres

def commence_par_alternative(mot, prefixe):
    if len(prefixe) > len(mot):
        return False
    return mot[:len(prefixe)] == prefixe

def finit_par_alternative(mot, suffixe):
    if len(suffixe) > len(mot):
        return False
    return mot[-len(suffixe):] == suffixe

def finissent_par(lst_mot, suffixe):
    resultat = []
    for mot in lst_mot:
        if finit_par_alternative(mot, suffixe):
            resultat.append(mot)
    return resultat

def commencent_par(lst_mot, prefixe):
    resultat = []
    for mot in lst_mot:
        if commence_par_alternative(mot, prefixe):
            resultat.append(mot)
    return resultat

def a_longueur(mot, n):
    return len(mot) == n

def liste_mots(lst_mot, prefixe, suffixe, n):
    return list(filter(
        lambda mot: commence_par_alternative(mot, prefixe) and finit_par_alternative(mot, suffixe) and a_longueur(mot, n),
        lst_mot
    ))

mots_test = ["chat", "chien", "souris", "elephant", "tigre", "lion", "cheval", "lapin", "oiseau", "poisson"]

print("1. Test mots_Nlettres:")
print(f"Mots de 4 lettres: {mots_Nlettres(mots_test, 4)}")
print(f"Mots de 5 lettres: {mots_Nlettres(mots_test, 5)}")
print(f"Mots de 10 lettres: {mots_Nlettres(mots_test, 10)}")
print()

print("2. Test commence_par_alternative:")
print(f"'chat' commence par 'ch': {commence_par_alternative('chat', 'ch')}")
print(f"'chat' commence par 'ca': {commence_par_alternative('chat', 'ca')}")
print(f"'chat' commence par 'chaton': {commence_par_alternative('chat', 'chaton')}")
print()

print("3. Test finit_par_alternative:")
print(f"'chien' finit par 'en': {finit_par_alternative('chien', 'en')}")
print(f"'chien' finit par 'at': {finit_par_alternative('chien', 'at')}")
print(f"'chat' finit par 'chaton': {finit_par_alternative('chat', 'chaton')}")
print()

print("4. Test commencent_par:")
print(f"Mots commençant par 'ch': {commencent_par(mots_test, 'ch')}")
print(f"Mots commençant par 'l': {commencent_par(mots_test, 'l')}")
print(f"Mots commençant par 'xyz': {commencent_par(mots_test, 'xyz')}")
print()

print("5. Test finissent_par:")
print(f"Mots finissant par 'n': {finissent_par(mots_test, 'n')}")
print(f"Mots finissant par 'at': {finissent_par(mots_test, 'at')}")
print(f"Mots finissant par 'eau': {finissent_par(mots_test, 'eau')}")
print()

print("6. Test a_longueur:")
print(f"'chat' a 4 lettres: {a_longueur('chat', 4)}")
print(f"'chat' a 5 lettres: {a_longueur('chat', 5)}")
print()

print("7. Test liste_mots:")
print(f"Mots de 4 lettres commençant par 'ch' et finissant par 't': {liste_mots(mots_test, 'ch', 't', 4)}")
print(f"Mots de 5 lettres commençant par 'l' et finissant par 'n': {liste_mots(mots_test, 'l', 'n', 5)}")
print(f"Mots de 6 lettres commençant par 't' et finissant par 'e': {liste_mots(mots_test, 't', 'e', 5)}")
print()

print("Test avec liste vide:")
print(f"mots_Nlettres([], 4): {mots_Nlettres([], 4)}")
print(f"commencent_par([], 'ch'): {commencent_par([], 'ch')}")
print()

print("Test avec chaîne vide:")
mots_avec_vide = ["", "a", "ab", "abc"]
print(f"mots_Nlettres avec chaîne vide: {mots_Nlettres(mots_avec_vide, 0)}")
print(f"commence_par_alternative('', ''): {commence_par_alternative('', '')}")
print(f"finit_par_alternative('', ''): {finit_par_alternative('', '')}")
print()


def dictionnaire(fichier):
    try:
        with open(f"{fichier}.txt", "r") as f:
            print("** Contenu du fichier **")
            c = f.readline()  # lecture de la première ligne
            while c != "":
                print(c, end="")  
                c = f.readline()  
            print("** fin **")
    except FileNotFoundError:
        print(f"Erreur: Le fichier {fichier}.txt n'a pas été trouvé.")
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier: {e}")

dictionnaire('littre')