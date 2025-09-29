def avancementdobjet(lst, nbemplacement):
    var=lst[0]
    liste1=[]
    liste2=[]
    if len(lst) > 2*nbemplacement:
        return 'pas de solution'
    for elt in lst:
        if var == elt :
            liste2.append(elt)
            lst.remove(elt)
    if len(lst)>nbemplacement:
        for i in range (nbemplacement):
                liste1.append(lst[i])
                lst.remove(lst[i])
        liste2.extend(lst)
    else :
        for i in range (len(lst)):
                liste1.append(lst[i])
                lst.remove(lst[i])
    return sorted(liste1) , sorted(liste2)