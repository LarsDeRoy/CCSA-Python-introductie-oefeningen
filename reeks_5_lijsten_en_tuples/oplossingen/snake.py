def beweeg(coordinaten, toets):
    if toets == '<':
        return (coordinaten[0]-1, coordinaten[1])
    if toets == '>':
        return (coordinaten[0]+1, coordinaten[1])
    if toets == 'v':
        return (coordinaten[0], coordinaten[1]-1)
    return (coordinaten[0], coordinaten[1]+1)

def teruggekeerd(lijst_twee_toetsen):
    teruggekeerdcombos = [sorted(['<','>']), sorted(['^','v'])]
    if sorted(lijst_twee_toetsen) in teruggekeerdcombos:
        return True
    return False

def laatste_levende_positie(lijst_toetsen):
    dood = False
    positie = beweeg((0,0), lijst_toetsen[0])
    i = 1
    while not dood and i < len(lijst_toetsen):
        if teruggekeerd(lijst_toetsen[i-1:i+1]):
            dood = True
        else:
            positie = beweeg(positie, lijst_toetsen[i])
            i += 1
    return (i, positie[0], positie[1])

# print(laatste_levende_positie(['>', '<', '^']))