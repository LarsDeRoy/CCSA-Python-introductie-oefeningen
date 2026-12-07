res = float(input())

#doe het getal maal 100
#zoek gehele getallen zodat de som en product gelijk zijn aan resultaat

geheel_res = round(res*100)

#brute kracht duurt te lang
# def bepaal_getallen_bruteforce(geheel_res):
#     if geheel_res == 0:
#         return [0,0,0]
#     for a in range (1, geheel_res+1):
#         for b in range (1, geheel_res+1-a):
#             for c in range (1, geheel_res+1-a-b):
#                 if a+b+c == geheel_res and a*b*c == geheel_res:
#                     return [a,b,c]
#     return [None,None,None]

#betere strategie: zoek alle delers van geheel_res en probeer daarvan alle combinaties
#MAAR duurt nog altijd te lang voor sommige opgaven...
# def bepaal_getallen(geheel_res):
#     if geheel_res == 0:
#         return [0,0,0]
#     #zoek alle delers van geheel_res
#     delersset = set([1.0])
#     for veelvoud in (1,10,100,1000): #enkel naar grotere veelvouden gaan indien nodig
#         deeltal = geheel_res*veelvoud
#         for i  in range (2, deeltal//2+1):
#             if (deeltal%i == 0):
#                 delersset.add(i)
#         delers = list(delersset)
#         #print(delers)

#         #de komma moet misschien wel nog verschoven worden binnen de delers
#         #tot twee plaatsen naar links
#         delersset = delersset | set([d*0.1 for d in delers]) | set([d*0.01 for d in delers])

#         delers = list(delersset)

#         # print(delers)
#         for a in delers:
#             for b in [x for x in delers if x>=a]:
#                 for c in [c for c in delers if c>=b]:
#                     if abs(a+b+c - geheel_res/100)<0.005 and abs(a*b*c - geheel_res/100)<0.005:
#                         return [a,b,c]
#     return [None,None,None]

#strategie overgenomen van student: telkens a*100 en b*100 in stappen van 1 verhogen en kijken of een product gevormd kan worden dat geheel_res oplevert
def bepaal_getallen(geheel_res):
    gevonden = False
    a = 0

    while a < int(geheel_res / 3) + 1 and not gevonden: #kleinste van de drie getallen, de andere twee moeten elk minstens 1/3 van res zijn (want som is res)
        b = a

        while b < int(geheel_res / 2) + 1 and not gevonden: #b<=c dus b kan maximaal de helft van res zijn (want c minstens even groot en som is res)
            mogelijke_c = geheel_res - a - b
            if b <= mogelijke_c and round((a / 100) * (b / 100) * (mogelijke_c / 100), 5) == geheel_res/100:
                print(f"€{a / 100:.2f} + €{b / 100:.2f} + €{(mogelijke_c) / 100:.2f} = €{a / 100:.2f} x €{b / 100:.2f} x €{(mogelijke_c) / 100:.2f} = €{geheel_res/100:.2f}")
                gevonden = True
            b += 1

        a += 1

bepaal_getallen(geheel_res)

# print('€{:.2f} + €{:.2f} + €{:.2f} = €{:.2f} x €{:.2f} x €{:.2f} = €{:.2f}'.format(a,b,c,a,b,c,res))