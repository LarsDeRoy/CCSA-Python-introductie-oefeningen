n = int(input())
beleefdheid = 0

for i  in range (1, n//2+1):
    som = 0
    j=i
    while som <= n:
        som+=j
        j+=1
        if(som == n):
            beleefdheid+=1

print(beleefdheid)