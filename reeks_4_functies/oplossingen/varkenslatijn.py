def varkenswoord(woord):
    klinkers = ('a','e','i','o','u','A','E','I','O','U')
    varkenswoord = ''
    teverplaatsenmedeklinkers = ''
    if woord[0] in klinkers:
        return woord+'way'
    begintmethoofdletter = woord[0].isupper()
    if len(woord) > 1 and woord[1].isupper() and woord[1] in klinkers:
        teverplaatsenmedeklinkers += woord[0]
    else:
        teverplaatsenmedeklinkers += woord[0].lower()
    i=1
    while i<len(woord) and woord[i] not in klinkers :
        teverplaatsenmedeklinkers += woord[i]
        i+=1
    if teverplaatsenmedeklinkers[-1] == 'q':
        if woord[i].lower()=='u':
            teverplaatsenmedeklinkers += woord[i]
            i+=1
    if i == len(woord):
        return teverplaatsenmedeklinkers+'ay'
    elif begintmethoofdletter:
        eersteletter = woord[i].upper()
    else:
        eersteletter = woord[i]
    return eersteletter+woord[i+1:]+teverplaatsenmedeklinkers+'ay'

def varkenslatijn(zin):
    woorden = []
    delimiters = []
    woord = ''
    delimiter = ''
    eersteisletter = zin[0].isalpha()
    vorigewasletter = eersteisletter
    for letter in zin:
        if letter.isalpha():
            if vorigewasletter:
                woord += letter
            else:
                delimiters.append(delimiter)
                delimiter=''
                woord = letter
                vorigewasletter=True
        else:
            if vorigewasletter and woord !='':
                woorden.append(woord)
                woord=''
                vorigewasletter=False
            delimiter+=letter
    if not delimiter == '':
        delimiters.append(delimiter)
    elif not woord == '':
        woorden.append(woord)
    varkenswoorden = [varkenswoord(w) for w in woorden]
    # print(woorden)
    # print(delimiters)
    zin = ''
    i=0
    if eersteisletter:
        zin += varkenswoorden.pop(0)
    while not (varkenswoorden == [] and delimiters == []):
        if not delimiters == []:
            zin += delimiters.pop(0)
        if not varkenswoorden == []:
            zin += varkenswoorden.pop(0)
    return zin

# print(varkenslatijn('(Come on guys, cheer up!)'))