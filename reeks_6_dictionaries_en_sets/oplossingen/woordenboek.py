def vertaling_toevoegen(woord, vertaling, woordenboek):
    woordenboek[woord] = vertaling

def vertaling(woord, woordenboek):
    if woord in woordenboek:
        return woordenboek[woord]
    return '???'