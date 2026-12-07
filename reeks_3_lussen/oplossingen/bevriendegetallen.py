a = int(input())
b = int(input())

bevriend = True

for (getal1,getal2) in ((a,b), (b,a)):
    som = 0
    #delers getal1 zoeken en optellen
    for i in range (1, getal1//2+1):
        if getal1%i == 0:
            som += i
    if not som == getal2:
        bevriend = False

welofniet = '' if bevriend else 'geen '
print(f'{a} en {b} zijn {welofniet}bevriende getallen')