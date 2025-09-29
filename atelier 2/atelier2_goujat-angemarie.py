"""Exercice 1"""

def moyenne_dune_lst(ma_liste: list) -> float:
    """
    Calcule la moyenne des éléments d'une liste.

    Paramètres :
        ma_liste (list) : Liste de nombres.

    Retourne :
        float : Moyenne des éléments de la liste. Retourne 0 si la liste est vide.
    """
    resultat = 0
    if len(ma_liste) == 0:
        return 0
    else:
        for i in range(len(ma_liste)):
            resultat += ma_liste[i]
        return resultat / len(ma_liste)
    
"""
print (moyenne_dune_lst([0,5,7,3]))
print (moyenne_dune_lst([2,7,9,8]))
print (moyenne_dune_lst([4,6,8,2]))
"""


def nb_sup_v1(ma_liste: list, element: int) -> list:
    """
    Retourne les éléments de la liste supérieurs à un certain seuil (version avec for et index).

    Paramètres :
        ma_liste (list) : Liste de nombres.
        element (int) : Seuil de comparaison.

    Retourne :
        list : Liste des éléments supérieurs à 'element'.
    """
    liste_nb_sup = []
    for i in range(len(ma_liste)):
        if ma_liste[i] > element:
            liste_nb_sup.append(ma_liste[i])
    return liste_nb_sup


def nb_sup_v2(ma_liste: list, element: int) -> list:
    """
    Retourne les éléments de la liste supérieurs à un certain seuil (version avec for-each).

    Paramètres :
        ma_liste (list) : Liste de nombres.
        element (int) : Seuil de comparaison.

    Retourne :
        list : Liste des éléments supérieurs à 'element'.
    """
    liste_nb_sup = []
    for elem in ma_liste:
        if element < elem:
            liste_nb_sup.append(elem)
    return liste_nb_sup


def nb_sup_v3(ma_liste: list, element: int) -> list:
    """
    Retourne les éléments de la liste supérieurs à un certain seuil (version avec while).

    Paramètres :
        ma_liste (list) : Liste de nombres.
        element (int) : Seuil de comparaison.

    Retourne :
        list : Liste des éléments supérieurs à 'element'.
    """
    liste_nb_sup = []
    i = 0
    while i < len(ma_liste):
        if ma_liste[i] > element:
            liste_nb_sup.append(ma_liste[i])
        i += 1
    return liste_nb_sup

"""
print(nb_sup_v1([2, 8, 1, 6], 4)) 
print(nb_sup_v1([10, 3, 5, 7], 6)) 
print(nb_sup_v1([0, 9, 4, 2], 5))



print(nb_sup_v2([2, 8, 1, 6], 4)) 
print(nb_sup_v2([10, 3, 5, 7], 6)) 
print(nb_sup_v2([0, 9, 4, 2], 5))


print(nb_sup_v3([2, 8, 1, 6], 4)) 
print(nb_sup_v3([10, 3, 5, 7], 6)) 
print(nb_sup_v3([0, 9, 4, 2], 5))

"""


def moy_sup(ma_liste: list, elt: int) -> float:
    """
    Calcule la moyenne des éléments de la liste qui sont supérieurs à un certain seuil.

    Paramètres :
        ma_liste (list) : Liste de nombres.
        elt (int) : Seuil de comparaison.

    Retourne :
        float : Moyenne des éléments supérieurs à 'elt'.
    """
    liste_nb_sup = []
    for i in range(len(ma_liste)):
        if ma_liste[i] > elt:
            liste_nb_sup.append(ma_liste[i])
    moyenne = sum(liste_nb_sup)
    return moyenne / len(liste_nb_sup)

"""
print(moy_sup([4, 1, 9, 2], 3))  
print(moy_sup([10, 3, 5, 7], 6))  
print(moy_sup([0, 9, 4, 2], 5)) 
"""



def val_max(lst: list) -> float:
    """
    Retourne la valeur maximale d'une liste.

    Paramètres :
        lst (list) : Liste de nombres.

    Retourne :
        float : Valeur maximale de la liste.
    """
    max = lst[0]
    for i in range(len(lst)):
        if max < lst[i]:
            max = lst[i]
    return max

"""
print(val_max([4, 1, 9, 2]))     
print(val_max([-5, -2, -8, -1])) 
print(val_max([10, 20, 5, 15]))
"""


def ind_max(lst: list) -> int:
    """
    Retourne l'indice de la valeur maximale dans une liste.

    Paramètres :
        lst (list) : Liste de nombres.

    Retourne :
        int : Indice de la valeur maximale.
    """
    max = lst[0]
    indice = 0
    for i in range(len(lst)):
        if max < lst[i]:
            max = lst[i]
            indice = i
    return indice

"""
print(ind_max([4, 1, 9, 2]))     
print(ind_max([-5, -2, -8, -1])) 
print(ind_max([10, 20, 5, 15]))
"""
