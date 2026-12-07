speler1 = input()
speler2 = input()

speler1wint = (
    ('schaar', 'blad'), 
    ('blad', 'steen'), 
    ('steen', 'hagedis'), 
    ('hagedis', 'Spock'),
    ('Spock', 'schaar'),
    ('schaar', 'hagedis'),
    ('hagedis', 'blad'),
    ('blad', 'Spock'),
    ('Spock', 'steen'),
    ('steen', 'schaar')
    )

if (speler1 == speler2):
    print('gelijkspel')
else:
    print(
        'speler1' if (speler1, speler2) in speler1wint 
        else 'speler2', 
        'wint')