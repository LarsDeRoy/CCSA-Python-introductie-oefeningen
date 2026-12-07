def dubbel(lijst):
    gezien = set()
    for getal in lijst:
        if getal not in gezien:
            gezien.add(getal)
        else:
            return getal
    return None

# print(dubbel([1, 2, 3, 4, 2]))
# 2
# print(dubbel([1, 2, 3, 4]))
# print(dubbel([1, 2, 3, 4, 5, 6, 100, -234, 15, 0, -20000, 15]))
# 15

def dubbels(lijst):
    eindedubbels = False
    unieke_el = set()
    dubbele_el = set()
    while not eindedubbels:
        a = dubbel(lijst)
        if a is None:
            eindedubbels = True
        else:
            while a in lijst:
                lijst.remove(a)
            dubbele_el.add(a)
    unieke_el = set(lijst)
    return (unieke_el, dubbele_el)


# print(dubbels([1, 2, 3, 4, 2]))
# # ({1, 3, 4}, {2})
# print(dubbels([2, 8, 8, 6, 10, -20, -4, -2, -4]))
# # ({2, 6, 10, -20, -2}, {8, -4})
# print(dubbels([1, 3, 5, 7, 2, 4, 6]))
# # ({1, 2, 3, 4, 5, 6, 7}, set())
