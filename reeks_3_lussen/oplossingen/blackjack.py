einde = False
totaal = 0

while not einde:
    kaart = int(input())
    totaal += kaart
    if kaart == 0:
        print(f'Voorzichtig gespeeld ({totaal})')
        einde = True
    elif totaal == 21:
        print('Gewonnen!')
        einde = True
    elif totaal > 21:
        print(f'Verbrand ({totaal})')
        einde = True
