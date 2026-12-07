roodpluswit = int(input())
witplusblauw = int(input())
operator = input() #blauwplusrood < witplusblauw of >

#minstens 2 blauwe, rode en witte rozen

blauw = 2
wit = 0
rood = 0
gevonden = False

while blauw <= witplusblauw - 2 and not gevonden:
    wit = witplusblauw - blauw
    rood = roodpluswit - wit
    if(wit >= 2 and rood >= 2):
        if(operator == '>'):
            if blauw + rood > wit + blauw:
                gevonden = True
        elif(operator == '<'):
            if blauw + rood < wit + blauw:
                gevonden = True
    if not gevonden:
        blauw +=1

print(blauw, wit, rood, sep = '\n')