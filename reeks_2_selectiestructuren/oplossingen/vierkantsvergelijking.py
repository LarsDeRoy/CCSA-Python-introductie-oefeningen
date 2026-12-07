coeffs = []
for i in range(3):
    coeffs.append(float(input()))

a,b,c = coeffs[:]

delta = b**2 - 4*a*c

if delta < 0:
    print('geen wortels')
elif delta ==0 :
    print('een wortel')
    print(-b/(2*a))
else:
    print('twee wortels')
    wortels = [(-b - delta ** (0.5))/(2*a), (-b + delta ** (0.5))/(2*a)]
    for wortel in sorted(wortels):
        print(wortel)