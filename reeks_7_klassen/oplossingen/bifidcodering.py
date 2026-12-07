class Bifid:
    def __init__(self, n, symbolen) -> None:
        if not 2<=n<=10:
            raise AssertionError('er moet gelden dat 2 <= n <= 10')
        if not len(symbolen) == n*n:
            raise AssertionError('aantal symbolen komt niet overeen met grootte van het rooster')
        self.n = n
        self.symbolen = symbolen

    def symbool(self, rij, kolom):
        if not (0<=rij<self.n and 0<=kolom<self.n):
            raise AssertionError('ongeldige positie in rooster')
        return self.symbolen[self.n*rij+kolom]
    
    def positie(self, symbool):
        if not (isinstance(symbool, str) and len(symbool) == 1):
            raise AssertionError('symbool moet uit 1 karakter bestaan')
        if not symbool in self.symbolen:
            raise AssertionError(f"onbekend symbool: '{symbool}'")
        index = self.symbolen.index(symbool)
        return (index//self.n, index%self.n)
    
    def codeer(self, tekst):
        rijnummers = [self.positie(symbool)[0] for symbool in tekst]
        kolomnummers = [self.positie(symbool)[1] for symbool in tekst]
        allecijfers = rijnummers + kolomnummers
        return ''.join([self.symbool(allecijfers[index], allecijfers[index+1]) for index in range(len(allecijfers)) if index%2==0])

    def decodeer(self, code):
        allecijfers = [self.positie(symbool)[i] for symbool in code for i in range(2)]
        #eerste helft = rijnummers, tweede helft = kolomnummers
        return ''.join([self.symbool(allecijfers[index], allecijfers[index+len(allecijfers)//2]) for index in range(len(allecijfers)//2)])

cijfer = Bifid(9, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdef' \
                    + 'ghijklmnopqrstuvwxyz .,;:?!"\'-()[]{}$=%')

# print(cijfer.symbool(2, 1))
# print(cijfer.symbool(7, 10))

print(cijfer.positie('T'))
# print(cijfer.positie('FOUT'))
# print(cijfer.positie('~'))

print(cijfer.codeer('This is a dead parrot!'))
print(cijfer.decodeer('WgwygeexfozQ(%II5D$I}O'))

# cijfer = Bifid(20, '...')
# cijfer = Bifid(3, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')