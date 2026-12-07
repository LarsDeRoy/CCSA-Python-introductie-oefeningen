aantalgekocht = int(input())
prijsperstuk = float(input())
barcodespercoupon = int(input())
mijlenpercoupon = int(input())

totaalbedrag = aantalgekocht*prijsperstuk
totaalmijlen = aantalgekocht//barcodespercoupon*mijlenpercoupon

print(f'Phillips spendeerde ${totaalbedrag} voor {totaalmijlen} frequent flyer mijlen.')