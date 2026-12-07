def letterfrequenties(zin):
    woordenboek = {}
    for kar in zin.lower():
        if kar in woordenboek:
            woordenboek[kar]+=1
        elif kar.isalpha():
            woordenboek[kar]=1
    return woordenboek

# print(letterfrequenties("fifteen e's, seven f's, four g's, six h's, eight i's, four n's, five o's, six r's, eighteen s's, eight t's, four u's, three v's, two w's, three x's"))

def letterposities(zin):
    zin = zin.lower()
    frequenties = letterfrequenties(zin)
    posities = {}
    for letter in frequenties:
        posities[letter] = {i for i in range(len(zin)) if zin[i] == letter}
    return posities

# posities = letterposities("fifteen e's, seven f's, four g's, six h's, eight i's, four n's, five o's, six r's, eighteen s's, eight t's, four u's, three v's, two w's, three x's")
# print(posities)
