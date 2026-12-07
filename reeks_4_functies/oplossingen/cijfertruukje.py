import math

def getdigits(n):
    if n == 0:
        return [0]
    digits = []
    aantaldigits = int(math.log10(n))+1
    for i in range(1, aantaldigits+1):
        digits.append(n%10)
        n = n//10
        # print(n)
    return digits

def even_oneven(getal):
    """
    >>> even_oneven(886328712442992)
    (10, 5)
    >>> even_oneven(10515)
    (1, 4)
    >>> even_oneven(145)
    (1, 2)
    """
    even,oneven = 0,0
    digits = getdigits(getal)
    # print(digits)
    for i in range(0, len(digits)):
        if digits[i]%2 == 0:
            even+=1
        else:
            oneven+=1
    return (even, oneven)

# print(even_oneven(25697))


def volgende(getal):

    """
    >>> volgende(886328712442992)
    10515
    >>> volgende(10515)
    145
    >>> volgende(145)
    123
    """
    (even,oneven) = even_oneven(getal)
    getalstring = str(even) + str(oneven) + str(even+oneven)
    return int(getalstring)

# print(volgende(886328712442992))

def stappen(getal):

    """
    >>> stappen(886328712442992)
    3
    >>> stappen(1217637626188463187643618416764317864)
    4
    >>> stappen(0)
    2
    >>> stappen(1)
    5
    >>> stappen(2)
    2
    >>> stappen(3)
    5
    """
    stappen = 0
    while True:
        if getal == 123:
            return stappen
        getal = volgende(getal)
        stappen +=1

# print(stappen(1217637626188463187643618416764317864))

if __name__ == '__main__':
    import doctest
    doctest.testmod()