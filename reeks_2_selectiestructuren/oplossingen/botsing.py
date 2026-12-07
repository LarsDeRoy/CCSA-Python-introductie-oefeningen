coordinaten = []
for i in range(8):
    coordinaten.append(int(input()))

x1, y1, x2, y2, x3, y3, x4, y4 = coordinaten[0:8]

# ligt de bovenste zijde van rechthoek 2 onder of net op de onderrand van rechthoek 1? 
# OF ligt de bovenste zijde van rechthoek 1 onder of net op de onderrand van rechthoek 2? 
# OF ligt de linkerzijde van rechthoek 2 rechts van of net op de rechterrand van rechthoek 1?
# OF ligt de linkerzijde van rechthoek 1 rechts van of net op de rechterrand van rechthoek 2?
# --> geen overlap
# alle andere gevallen
# --> wel overlap

onderrandrechthoek1 = min(y1,y2)
bovenrandrechthoek1 = max(y1,y2)
rechterrandrechthoek1 = max(x1,x2)
linkerrandrechthoek1 = min(x1,x2)

onderrandrechthoek2 = min(y3,y4)
bovenrandrechthoek2 = max(y3,y4)
rechterrandrechthoek2 = max(x3,x4)
linkerrandrechthoek2 = min(x3,x4)

botsing = not(bovenrandrechthoek2 <= onderrandrechthoek1 
              or bovenrandrechthoek1 <= onderrandrechthoek2 
              or linkerrandrechthoek2 >= rechterrandrechthoek1 
              or linkerrandrechthoek1 >= rechterrandrechthoek2)


aanvullingtekst = 'geen ' if not botsing else ''
print(aanvullingtekst+'botsing')
