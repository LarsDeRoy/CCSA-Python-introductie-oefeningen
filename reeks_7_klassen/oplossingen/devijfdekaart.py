from functools import total_ordering
rangen = ('aas', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'boer', 'vrouw', 'heer')
kleuren = ('klaveren', 'ruiten', 'harten', 'schoppen')

@total_ordering
class Kaart:
    def __init__(self, rang, kleur):
        if not rang in rangen or not kleur in kleuren:
            raise AssertionError('ongeldige kaart')
        self.rang = rang
        self.kleur = kleur
    def __str__(self) -> str:
        return f'{self.kleur} {self.rang}'
    def __repr__(self) -> str:
        return f"Kaart(rang='{self.rang}', kleur='{self.kleur}')"
    def __eq__(self, other) -> bool:
        return bool(self.kleur == other.kleur and self.rang == other.rang)
    def __lt__(self, other) -> bool:
        comp = rangen.index(self.rang) - rangen.index(other.rang)
        if comp < 0 or (comp == 0 and kleuren.index(self.kleur) - kleuren.index(other.kleur)<0):
            return True
        return False

def vijfde_kaart(vierkaarten):
    k1, k2, k3, k4 = vierkaarten
    #k1 geeft de kleur en startrang aan
    #k2, k3 en k4 geven aantal stappen aan door hun volgorde
    if k2 < k3 < k4:
        stappen = 1
    elif k2 < k4 < k3:
        stappen = 2
    elif k3 < k2 < k4:
        stappen = 3
    elif k4 < k2 < k3:
        stappen = 4
    elif k3 < k4 < k2:
        stappen = 5
    elif k4 < k3 < k2:
        stappen = 6
    indexouderang = rangen.index(k1.rang)
    indexnieuwerang = (indexouderang+stappen)%len(rangen)
    rang = rangen[indexnieuwerang]
    return Kaart(rang, k1.kleur)

k1 = Kaart('aas', 'schoppen')
print(repr(k1))
k2 = Kaart(rang='aas', kleur='schoppen')
print(Kaart('aas', 'schoppen'))
# k3 = Kaart('koeken', 'troef')
print(Kaart('aas', 'schoppen') < Kaart('boer', 'harten'))
print(Kaart('aas', 'schoppen') >= Kaart('boer', 'harten'))

print(vijfde_kaart([Kaart('7', 'schoppen'), Kaart('vrouw', 'harten'), Kaart('8', 'klaveren'), Kaart('3', 'ruiten')]))
