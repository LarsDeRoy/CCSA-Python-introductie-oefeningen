import math

def driehoek(r):
    if not isinstance(r, int) or r < 0:
        raise AssertionError('ongeldig aantal rijen')
    rijen = []
    if r == 0:
        return rijen
    rijen.append([1])
    if r == 1:
        return rijen
    for i in range(0,r-1):
        hulprij = [0] + rijen[i] + [0]
        rijen.append([hulprij[i]+hulprij[i+1] for i in range(len(hulprij)-1)])
    return rijen

#print(driehoek(3.5))

def zeshoek(r, k):
    rijen = driehoek(r+1)
    r=r-1
    k=k-1
    try:
        zeshoek = rijen[r-1][k-1:k+1] + [rijen[r][k+1]] + rijen[r+1][k+1:k-1:-1] + [rijen[r][k-1]]
        if len(zeshoek) == 6:
            return zeshoek
        raise IndexError
    except IndexError:
        raise AssertionError('ongeldige interne positie')
    
#print(zeshoek(2,1))

def kwadraat(r,k):
    zh = zeshoek(r,k)
    string = ' x '.join([str(getal) for getal in zh])
    product = math.prod(zh)
    wortel = int(math.sqrt(product))
    string += " = {0} = {1} x {1}".format(product, wortel)
    return string

#print(kwadraat(3,3))