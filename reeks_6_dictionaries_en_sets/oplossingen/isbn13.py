def overzicht(codes):
    eng = 'Engelstalige landen'
    overige = 'Overige landen'
    registratiegroepen = {
        0: eng,
        1: eng,
        2: 'Franstalige landen',
        3: 'Duitstalige landen',
        4: 'Japan',
        5: 'Russischtalige landen',
        7: 'China',
        6: overige,
        8: overige,
        9: overige
    }
    telling = {
        eng:0, 
        'Franstalige landen':0,
        'Duitstalige landen':0,
        'Japan':0,
        'Russischtalige landen':0,
        'China':0,
        overige:0, 
        'Fouten':0
        } 
    for code in codes:
        if not geldigcontrolecijfer(code) or not code[0:3] in ['978', '979'] or not int(code[3]) in registratiegroepen:
            telling['Fouten']+=1
        else:
            groep = registratiegroepen[int(code[3])]
            telling[groep]+=1

    for groep in telling:
        print(groep+':', telling[groep])

def geldigcontrolecijfer(isbncode):
    if not len(isbncode) == 13:
        return False
    o = 0
    e = 0
    for index, cijfer in enumerate(isbncode[0:12]):
        if index%2==0:
            o+=int(cijfer)
        else:
            e+=int(cijfer)
    controlecijfer = (10 - (o+3*e)%10)%10
    if int(isbncode[12])== controlecijfer:
        return True
    return False


codes = [
'9789743159664', '9785301556616', '9797668174969', '9781787559554',
'9780817481461', '9785130738708', '9798810365062', '9795345206033', 
'9792361848797', '9785197570819', '9786922535370', '9791978044523', 
'9796357284378', '9792982208529', '9793509549576', '9787954527409', 
'9797566046955', '9785239955499', '9787769276051', '9789910855708', 
'9783807934891', '9788337967876', '9786509441823', '9795400240705', 
'9787509152157', '9791478081103', '9780488170969', '9795755809220', 
'9793546666847', '9792322242176', '9782582638543', '9795919445653', 
'9796783939729', '9782384928398', '9787590220100', '9797422143460', 
'9798853923096', '9784177414990', '9799562126426', '9794732912038', 
'9787184435972', '9794455619207', '9794270312172', '9783811648340', 
'9799376073039', '9798552650309', '9798485624965', '9780734764010', 
'9783635963865', '9783246924279', '9797449285853', '9781631746260', 
'9791853742292', '9781796458336', '9791260591924', '9789367398012' 
]
overzicht(codes)