def alfabetisch(zin):
    woorden = zin.split()
    gesorteerd = sorted(woorden)
    nieuwezin = ' '.join(gesorteerd)
    return nieuwezin