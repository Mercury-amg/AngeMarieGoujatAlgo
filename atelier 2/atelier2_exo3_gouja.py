def separer(lst):
    valnegatif = []
    valnul = []
    valpositif = []

    for elt in lst:
        if elt < 0:
            valnegatif.append(elt)
        elif elt == 0:
            valnul.append(elt)
        else:
            valpositif.append(elt)

    lsep = []
    lsep.extend(valnegatif)
    lsep.extend(valnul)
    lsep.extend(valpositif)

    return lsep


liste = [-3, 0, 5, -1, 2, 0]
print(separer(liste))


liste1 = [7, -2, 0, 3, -5, 0, 8]
print(separer(liste1))


liste2 = [-10, -1, 0, -3, 0]
print(separer(liste2))
def separer(lst):
    return [elt for elt in lst if elt < 0] + [elt for elt in lst if elt == 0] + [elt for elt in lst if elt > 0]