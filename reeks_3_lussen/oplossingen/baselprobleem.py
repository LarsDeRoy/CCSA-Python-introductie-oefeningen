import math

# deel 1 - alternatief met list comprehension
# termen = [1/(i**2) for i in range(1,101)] # van 1 tot en met 100
# totaal = sum(termen)
# print(totaal)

# deel 1
totaal = 0

for i in range(1,101):
    totaal += 1/(i**2)

print(totaal)

# deel 2
i=0
totaal = 0
referentie = (math.pi**2)/6 
verschil = 1

while verschil > 1/100:
    i+=1
    totaal += 1/(i**2)
    verschil = abs(totaal - referentie)

print(i)