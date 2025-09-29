"""exercice 2"""

def  positionv1(lst:list,elt:int)->int :
        for i in range(len(lst)):
            if elt not in lst :
                return -1
            elif elt == lst[i]:
                return i

def  positionv2(lst:list,elt:int)->int :
    i=0
    while i < len(lst):
        if elt not in lst :
            return -1
        elif elt == lst[i]:
            return i
        i+=1
        

def nb_occurrences(lst,e) :
    occurence=0
    for i in range(len(lst)):
        if e == lst[i] :
            occurence+=1
    return occurence