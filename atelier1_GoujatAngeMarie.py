import math
from typing import Union

""" EXERCICE 1 """

def message_imc(imc:float)->str:  
    
    """
    Analyse l'indice de masse corporelle (IMC) fourni et affiche une interprétation
    sous forme de message selon les seuils standards de classification de l'IMC :
    dénutrition, maigreur, corpulence normale, surpoids, obésité modérée, sévère ou morbide.
    
    Paramètre :
    - imc (float) : l'indice de masse corporelle à analyser.
    
    Retour :
    - Aucun (affiche directement le message correspondant).
    """

    if imc < 16.5 :
        print('denutrition ou famine')
    elif imc >=16.5 and imc<18.5 :
        print('maigreur')
    elif imc >=18.5 and imc<25 :
        print('corpulence normale')
    elif imc >=25 and imc<30 :
        print('surpoids')
    elif imc >=30 and imc<35 :
        print('obesite moderee')
    elif imc >=35 and imc<40 :
        print('obesite severe')
    else :
        print('obesite morbide')

"""message_imc(18)"""





        

""" EXERCICE 2 """

def est_bissextile(annee:int)->bool:
    """
    Détermine si une année donnée est bissextile ou non selon les règles du calendrier grégorien.
    
    Paramètre :
    - annee (int) : l'année à tester.
    
    Retour :
    - bool : True si l'année est bissextile, False sinon.
    """

    return ((annee%4==0) and (annee%100!=0)) or ((annee%4==0) and (annee%100==0) and (annee%400==0))   

"""print (est_bissextile(2025))"""             

""" EXERCICE 3 """

def Distance(PointA:list, PointB:list)->float:
    """
    Calcule la distance euclidienne entre deux points dans l'espace à trois dimensions.
    
    Paramètres :
    - PointA (list ou tuple) : coordonnées [x, y, z] du premier point.
    - PointB (list ou tuple) : coordonnées [x, y, z] du second point.
    
    Retour :
    - float : distance entre les deux points.
    """
    return math.sqrt((PointB[0] - PointA[0])**2 + (PointB[1] - PointA[1])**2 + (PointB[2] - PointA[2])**2)

print( Distance([1,2,3], [3,2,1]))







""" EXERCICE 4 """

def EstTriangle(a:int, b:int, c:int)->str:
    """
    Vérifie si trois longueurs peuvent former un triangle selon l'inégalité triangulaire.
    
    Paramètres :
    - a (int) : longueur du premier côté.
    - b (int) : longueur du deuxième côté.
    - c (int) : longueur du troisième côté.
    
    Retour :
    - Aucun (affiche directement le résultat).
    """

    if (a < b+c) and (b < a+c) and (c < b+a) :
        print('On peut former un triangle.')
    else : 
        print('On ne peut pas former de triangle.')
    
EstTriangle(1, 1, 1)







""" EXERCICE 5 """
    
LISTEDESPOIDS={'mg':10**-3, 'cg': 10**-2, 'dg':10**-1, 
                    'g': 1, 'dag':10**1, 'hg':10**2, 'kg':10**3 }

def ConversionMasse(masse:int, UniteDepart:str, 
    UniteArrivee:str)-> tuple[Union[int,str],str]:
    """ effectue un changement d'unite d'une masse donnee
    
    """
    changement = LISTEDESPOIDS[UniteDepart
             ]/LISTEDESPOIDS[UniteArrivee]
    return masse*changement , UniteArrivee

print(ConversionMasse(45, 'g', 'kg'))








                        
""" EXERCICE 6 """

def CalcumerMesImpots(MonRevenu:float)-> Union[float, str]:
    """
    Calcule le montant des impôts à payer en fonction du revenu annuel selon les tranches fiscales.
    
    Paramètre :
    - MonRevenu (int) : le revenu annuel en euros.
    
    Retour :
    - float ou str : montant des impôts à payer ou message indiquant qu'aucun impôt n'est dû.
    """

    if MonRevenu>=11498 and MonRevenu <= 29315 :
        return MonRevenu*0.11
    elif MonRevenu>=29316 and MonRevenu <= 83823 :
        return MonRevenu*0.30
    elif MonRevenu>=83824 and MonRevenu <= 180294 :
        return MonRevenu*0.41
    elif MonRevenu>180294  :
        return MonRevenu*0.45
    else :
        return "Pas d'impot a reverser"

dictionnaireimpot={'tranche1':1959.87,'tranche2':16352.1,
                   'tranche3':39552.7}

def calculimpotv2(monrevenu:float )->Union [float,str]:
    if monrevenu>=11498 and monrevenu <= 29315 :
        return (monrevenu-11498)*0.11
    elif monrevenu>=29316 and monrevenu <= 83823 :
        return ((monrevenu-29316)*0.30) + dictionnaireimpot['tranche1']
    elif monrevenu>=83824 and monrevenu <= 180294 :
        return ((monrevenu-83824)*0.41)+ dictionnaireimpot['tranche1']+ dictionnaireimpot['tranche2']
    elif monrevenu>180294  :
        return ((monrevenu-180294)*0.45) + dictionnaireimpot['tranche1']+ dictionnaireimpot['tranche2']+ dictionnaireimpot['tranche3']
    else :
        return "Pas d'impot a reverser"

print (CalcumerMesImpots(25000))
print (calculimpotv2(25000))