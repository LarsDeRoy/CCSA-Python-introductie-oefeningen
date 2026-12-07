invoer = []
for i in range(4):
    invoer.append(int(input()))

startuur, startmin, einduur, eindmin = invoer[:]

if startuur < 18 or einduur < startuur:
    print('ongeldige invoer')
else:
    startuurkommagetal = startuur + startmin/60
    einduurkommagetal = einduur + eindmin/60
    #eerst alles aan 2 euro per uur rekenen
    prijs = (einduurkommagetal - startuurkommagetal)*2
    #indien nodig 2 euro per uur bonus na 21u30
    if einduurkommagetal > 21.5:
        beginbonus = max(21.5, startuurkommagetal)
        prijs+= (einduurkommagetal - beginbonus) * 2
    print(prijs)
