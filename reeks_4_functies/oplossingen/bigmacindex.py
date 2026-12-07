def waardering(prijs, koers):
    burgerwisselkoers = prijs/4.07
    v = ((burgerwisselkoers - koers)/koers*100)
    if v <=-25:
        return "sterk ondergewaardeerd"
    elif v <= -5:
        return "ondergewaardeerd"
    elif v <= 5:
        return "ongeveer gelijk"
    elif v <= 25:
        return "overgewaardeerd"
    else:
        return "sterk overgewaardeerd"

def wisselkoersanalyse(prijs_en_eenheid:str, koers):
    munteenheid = prijs_en_eenheid[prijs_en_eenheid.find(' ')+1:]
    prijs = float(prijs_en_eenheid[:prijs_en_eenheid.find(' ')+1])
    return f'De {munteenheid} is {waardering(prijs,koers)} ten opzichte van de dollar.'