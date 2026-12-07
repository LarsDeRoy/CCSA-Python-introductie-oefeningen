import math

def getdigits(n):
    digits = []
    aantaldigits = int(math.log10(n))+1
    for i in range(1, aantaldigits+1):
        digits.append(n%10)
        n = n//10
        # print(n)
    return digits

def csom(n):
    if n<10:
        return n
    digits = getdigits(n)
    return csom(sum(digits))