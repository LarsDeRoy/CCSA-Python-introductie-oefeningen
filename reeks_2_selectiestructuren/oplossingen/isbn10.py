#lees tien getallen in
cijfers = []
for i in range(10):
    cijfers.append(int(input()))

controlecijfer = 0

for index, cijfer in enumerate(cijfers[0:9]):
    controlecijfer += (index+1) * cijfer

controlecijfer %= 11

#print OK of FOUT
if controlecijfer == cijfers[9]:
    print('OK')
else:
    print('FOUT')