h = int(input())
b = int(input())

hoekpunten = {(0,0):'linkeronderpocket', (0,h):'linkerbovenpocket', (b,h):'rechterbovenpocket', (b,0):'rechteronderpocket'}

#als de bal een pocket raakt, einde programma
#als de bal een boven- of onderband raakt, verandert de verticale richting
#als de bal een linker- of rechterband raakt, wisselt de horizontale richting

#bal valt in de pocket als die op het traject ligt
#hoe bepaal je de band die geraakt wordt?

#richting aangeven met gaat_omhoog en gaat_rechts op True of False
#start linksonder en beweegt naar rechtsboven:
stap_verticaal = 1 #-1 indien omlaag
stap_horizontaal = 1 #-1 indien naar links
huidigpunt = (0,0)

inpocket = False

def printpunt(punt) -> str:
    x,y = punt #unpack tuple
    return f'({x}, {y})'

while not inpocket:
    huidigpunt = (huidigpunt[0] + stap_horizontaal, huidigpunt[1] + stap_verticaal)
    if huidigpunt in hoekpunten:
        print(hoekpunten[huidigpunt], printpunt(huidigpunt))
        inpocket = True
    elif huidigpunt[0] in [0,b]:
        stap_horizontaal *= (-1)
        print('linkerband' if not huidigpunt[0] else 'rechterband', printpunt(huidigpunt))
    elif huidigpunt[1] in [0,h]:
        stap_verticaal *= (-1)
        print('onderband' if not huidigpunt[1] else 'bovenband', printpunt(huidigpunt))
