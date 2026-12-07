def nieuw_kaartspel(kleuren, waarden):
    return [kleur + waarde for kleur in kleuren for waarde in waarden]

def splits_kaartspel(kaartenlijst):
    return (kaartenlijst[:len(kaartenlijst)//2], kaartenlijst[len(kaartenlijst)//2:])

def faro_shuffle(kl1, kl2):
    #kl2 is even lang of juist 1 element langer dan k1
    return [kl1[i//2] if i%2==0 else kl2[i//2] for i in range(len(kl1)+len(kl2)-1)] + [kl2[-1]]
print(faro_shuffle([],['James 7']))