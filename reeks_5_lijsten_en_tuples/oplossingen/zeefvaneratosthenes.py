import math

def zeef(n):
    getallen = range(2,n+1)
    for i in range(2,int(math.sqrt(n))+1):
        getallen = [getal for getal in getallen if getal < i**2 or getal%i!=0]
    return getallen

print(zeef(30))