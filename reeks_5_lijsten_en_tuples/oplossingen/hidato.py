def eerste(oplossing):
    for rijindex, rij in enumerate(oplossing):
        if 1 in rij:
            return (rijindex, rij.index(1))

# hidato = ((18, 19, 20, 4, 5), (17, 1, 3, 6, 8), (16, 13, 2, 9, 7), (14, 15, 12, 11, 10))
# print(eerste(hidato))

def opvolger(oplossing, r, k):
    v = oplossing[r][k]
    #let op: we gaan rijen r-1 tot en met r+1 onderzoeken maar
    # r-1 en r+1 kunnen out of bounds zijn
    geldigeindexen = [rijindex for rijindex in range(r-1, r+2) if 0 <= rijindex < len(oplossing) ]
    for rijindex in geldigeindexen:
        rij = oplossing[rijindex]
        if v+1 in rij:
            kolomindex = rij.index(v+1)
            if abs(kolomindex-k) <= 1:
                return (rijindex, kolomindex)
    return (None,None)

# print(opvolger([[5, 4, 11, 2], [6, 10, 3, 12], [7, 8, 9, 1]], 2, 3))

def laatste(oplossing):
    vorige = eerste(oplossing)
    v = 1
    volgende = vorige
    while volgende != (None,None):
        vorige = volgende
        volgende = opvolger(oplossing, vorige[0], vorige[1])
    return vorige

# print(laatste([[5, 4, 11, 12], [6, 10, 3, 2], [7, 8, 9, 1]]))

def hidato(oplossing):
    eindcel = laatste(oplossing)
    aantalcellen = len(oplossing)*len(oplossing[0])
    if oplossing[eindcel[0]][eindcel[1]] == aantalcellen:
        return True
    return False