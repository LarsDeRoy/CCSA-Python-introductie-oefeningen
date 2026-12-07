def bovensteboven(n):
    vrienden = (('6','9'),('9','6'),('8','8'),('1','1'),('0','0'))
    getalstring = str(n)
    num_digits = len(getalstring)
    for i in range(0, num_digits//2):
        if not ((getalstring[i],getalstring[-1-i]) in vrienden):
            # print((getalstring[i],getalstring[-1-i]))
            return False
    if num_digits%2 != 0:#oneven aantal digits: middelste nog controleren
        if not ((getalstring[num_digits//2], getalstring[num_digits//2]) in vrienden):
            # print((getalstring[num_digits//2], getalstring[num_digits//2]))
            return False
    return True

def volgende(n):
    gevonden = False
    while not gevonden:
        n+=1
        if bovensteboven(n):
            return n