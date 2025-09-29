import random
cpook=True
while cpook:
    cpo = input("Voulez-vous jouer contre l'ordinateur (Max 5 parties) O/N ? " )
    cpook=False
    if cpo != 'O' :
        if cpo != 'N' :
            print("Je n'ai pas compris votre réponse")
            cpook=True
if cpo == 'O':
    n1 = input("Quel est votre nom ? ")
    print("Bienvenu ",n1, " nous allons jouer ensemble \n")
    n2 = 'Machine'
s1 = 0
np = 0
if cpo == 'N':
    n1 = input("Quel est votre nom ? ")
    print("Bienvenu ",n1, " nous allons jouer ensemble")
    n2 = input("Quel est le nom du deuxième joueur ?")
    print("Bienvenu ",n2, " nous allons jouer ensemble \n")

c = True
p2 = 0
while c == True:
    np += 1 
    c1ok=True    
    while c1ok:
        c1ok=False
        print("Joueur ", n1)
        c1 = input(" faîtes votre choix parmi (pierre, papier, ciseaux, puis): ")
        if c1 != 'pierre': 
            if c1 != 'papier':
                if c1 != 'ciseaux':
                    if c1!='puis':
                        print("Je n'ai pas compris votre réponse")
                        c1ok = True

    if n2 == 'Machine': 
        #Ici il faudrait plutôt vérifier que cpo == 'O' autrement
        #il y a un problème si le joueur 2 s'appelle Machine !
        e2 = ['papier','pierre','ciseaux','puis'][random.randint(0, 3)]


    if n2 != 'Machine':
        j2bon=True
        print("Joueur", n2)
        while j2bon :
            print("Joueur ", n2)
            e2 = input(" faîtes votre choix parmi (pierre, papier, ciseaux, puis): ")
            j2bon = False
            if e2 != 'pierre': 
                print('ezf')
                if e2 != 'papier':
                    if e2 != 'ciseaux':
                        if e2!='puis':
                            j2bon = True
                            print("Je n'ai pas compris votre réponse")

    #On affiche les choix de chacun
    print("Si on récapitule :",n1, c1, "et", n2, e2,"\n")


    #On regarde qui a gagné cette manche on calcule les points et on affiche le résultat
    tuplejoue1=(c1,e2)
    tuplejoue2=(e2,c1)
    gagnant=[('pierre','ciseaux'),('ciseaux','papier'),('papier','pierre'),('papier','puis'),('puis','ciseaux'),('puis','pierre')]
    if tuplejoue1 in gagnant:
        w12 = n1
        s1 = s1 + 1
        p2 = p2 + 0
        print("le gagnant est",w12)
        print("Les scores à l'issue de cette manche sont donc",n1, s1, "et", n2, p2, "\n")
    elif tuplejoue2 in gagnant:
        w12 = n2
        s1 = s1 + 0
        p2 = p2 + 1
        print("le gagnant est",w12)
        print("Les scores à l'issue de cette manche sont donc",n1, s1, "et", n2, p2, "\n")
    else:
        w12 = "aucun de vous, vous être ex æquo"
        s1 = s1 + 0
        p2 = p2 + 0
        print("le gagnant est",w12)
        print("Les scores à l'issue de cette manche sont donc",n1, s1, "et", n2, p2, "\n")
    

 
    if np ==1 or np ==2 or np==3 or np==4:
        c = True
    if np ==5:
        c = False
        
    if np<=4:
        #On propose de c ou de s'arrêter 
        gook=False
        while not gook:
            go = input("Souhaitez vous refaire une partie {} contre {} ? (O/N) ".format(n1,n2))
            if go == 'O':
                c = True
                gook = True
            elif go == 'N':
                c = False
                gook = True
            else:
                gook = False
                print("Vous ne répondez pas à la question ")
            
        
if c == False :
    print("Merci d'avoir joué ! A bientôt")