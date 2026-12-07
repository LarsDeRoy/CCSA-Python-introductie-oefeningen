def zien(personen):
    aantalrood = [personen[0:i].count('R') for i in range(0,len(personen))]
    kleuren = tuple('B' if aantal%2==0 else 'R' for aantal in aantalrood)
    return kleuren

def zeggen(personen):
    personen = list(personen)
    for i in range(len(personen)-2, -1, -1):
        if personen[i+1:].count('R')%2!=0:
            personen[i] = kleurwisselen(personen[i])
    return tuple(personen)

def kleurwisselen(kleur):
    if kleur == 'R':
        return 'B'
    return 'R'


#print(zien('BBRBRBRBBRBR'))
#print(zeggen(['B', 'R', 'B', 'B', 'R', 'B', 'B', 'R', 'R', 'B']))