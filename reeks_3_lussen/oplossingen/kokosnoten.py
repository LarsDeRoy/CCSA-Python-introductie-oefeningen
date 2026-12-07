p = int(input())
k = int(input())

# n = range(1,p+1)
# a = [None]*(p+1) #aantal kokosnoten in de hoop voor piraat 1, 2, ...; laatste element = kokosnoten over de volgende ochtend
# b = [None]*p #door piraat 1, 2, ... verstopte kokosnoten (=een vijfde van a)
# c = [None]*p #kokosnoten van piraat 1, 2, ... voor de aap (=rest na verdeling van a)

# a[0] = k

# for i in range(p): #piraat op index 0 t.e.m. p-1
#     b[i] = a[i] // 5
#     c[i] = a[i] % 5
#     a[i+1] = a[i]-b[i]-c[i] # of b[i]*4



a = k #aantal overgebleven kokosnoten in de hoop
b = 0 #verstopte kokosnoten (=een vijfde van a)
c = 0 #kokosnoten voor de aap (=rest na verdeling van a)

def schrijfnoten(x):
    if x == 0:
        return 'geen noten'
    elif x == 1:
        return '1 noot'
    else:
        return f'{x} noten'

for n in range(1,p+2): #piraat 1 t.e.m. p, en de eindverdeling
    b = a // p
    c = a % p
    if n <= p: #piraat 1 t.e.m. p
        print(f'{schrijfnoten(a)} = {schrijfnoten(b)} voor piraat#{n} en {schrijfnoten(c)} voor de aap')
    else: #volgende ochtend
        print(f'elke piraat krijgt {schrijfnoten(b)} en {schrijfnoten(c)} voor de aap')
    a = b*(p-1)