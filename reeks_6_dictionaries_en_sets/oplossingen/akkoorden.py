akkoorden = {
    '': [0, 4, 7],
    'm': [0, 3, 7],
    '7': [0, 4, 7, 10],
    'm7': [0, 3, 7, 10],
    'M7': [0, 4, 7, 11]
}

def ontleding(kortenotatie):
    aantalkarsgrondnoot = 2 if '#' in kortenotatie else 1

    grondnoot = kortenotatie[0:aantalkarsgrondnoot]
    akkoordtype = kortenotatie[aantalkarsgrondnoot:]

    return (grondnoot, akkoordtype)

# print(ontleding('D#M7'))

def noten(grondnoot, toonintervallen):
    noten = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    beginindex = noten.index(grondnoot)
    lijst = []
    for incr in toonintervallen:
        lijst.append(noten[(beginindex+incr)%len(noten)])

    return lijst

# print(noten('D#', [0, 4, 7, 11]))

def akkoord(kortenotatie, naamakkoorden_intervallendict, akkoordsymbolen_akkoordnamendict):
    grondnoot, akkoordtype = ontleding(kortenotatie)
    #toonintervallen achterhalen: eerst akkoordtype omzetten naar naam, dan naam naar intervallen:
    toonintervallen = naamakkoorden_intervallendict[akkoordsymbolen_akkoordnamendict[akkoordtype]]
    return tuple(noten(grondnoot, toonintervallen))

# akkoordtypes = {'majeur':[0, 4, 7], 'mineur':[0, 3, 7], 'dominant septiem':[0, 4, 7, 10], 'mineur septiem':[0, 3, 7, 10], 'majeur septiem':[0, 4, 7, 11]}
# akkoordsymbolen = {'':'majeur', 'm':'mineur', '7':'dominant septiem', 'm7':'mineur septiem', 'M7':'majeur septiem'}
# print(akkoord('F', akkoordtypes, akkoordsymbolen))
# ('F', 'A', 'C')
# print(akkoord('Gm7', akkoordtypes, akkoordsymbolen))
# ('G', 'A#', 'D', 'F')
# print(akkoord('D#M7', akkoordtypes, akkoordsymbolen))
# ('D#', 'G', 'A#', 'D')