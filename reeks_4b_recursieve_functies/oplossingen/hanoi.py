def hanoihelper(n, palen = ['A','B','C'], aantalstappen = 0, stappenprinten = True):
    paala = palen[0]
    paalb = palen[1]
    paalc = palen[2]
    if n == 1:
        print(f"Schijf {n} van {paala} naar {paalc}")
        aantalstappen+=1
    else:
       aantalstappen = hanoihelper(n-1, [paala, paalc, paalb], aantalstappen, False)
       print(f"Schijf {n} van {paala} naar {paalc}")
       aantalstappen+=1
       aantalstappen = hanoihelper(n-1, [paalb, paala, paalc], aantalstappen, False)
    if stappenprinten:
        print(aantalstappen, 'stappen gedaan')
    return aantalstappen

def hanoi(n):
    hanoihelper(n)