def iszigzag(reeks):
    for i in range (0,len(reeks)-1,2):
        if reeks[i] < reeks[i+1]:
            return False
        if i+2 > len(reeks)-1:
            break
        if reeks[i+1] > reeks[i+2]:
            return False
    return True

#print(iszigzag((20, 5, 10, 2, 80, 6, 100, 3)))
# print(iszigzag([10,13]))

def zigzag_traag(reeks):
    list.sort(reeks)
    for i in range(0,len(reeks)-1,2):
        if reeks[i] != reeks[i+1]:
            reeks[i], reeks[i+1] = reeks[i+1], reeks[i]

# reeks = [10,20]
# zigzag_traag(reeks)
# print(reeks)

def zigzag_snel(reeks):
    for i in range(0,len(reeks),2):
        if i > 1:
            if reeks[i] < reeks[i-1]:
                reeks[i], reeks[i-1] = reeks[i-1], reeks[i]
        if i+1 <= len(reeks)-1:
            if reeks[i] < reeks[i+1]:
                reeks[i], reeks[i+1] = reeks[i+1], reeks[i]

# reeks = [10, 90, 49, 2, 1, 5, 23]
# zigzag_snel(reeks)
# print(reeks)