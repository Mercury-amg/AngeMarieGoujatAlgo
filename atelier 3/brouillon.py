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
print (outputStr('chaine', [0]))
print (outputStr('chaine', [0,1]))
print (outputStr('chaine', [0,1,2]))
print (outputStr('chaine', [0,1,2,3]))
print (outputStr('chaine', [0,1,2,3,4]))
print (outputStr('chaine', [0,1,2,3,4,5]))