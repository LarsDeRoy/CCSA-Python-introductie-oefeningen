zijde = input()

if zijde == 'waarde':
    waarde = int(input())
    antwoordspeler = input()
    juistantwoord = 'ja' if waarde % 2 == 0 else 'nee'
    omschrijvingkaart = f'waarde {waarde}'
else:
    kleur = input()
    antwoordspeler = input()
    juistantwoord = 'ja' if kleur != 'rood' else 'nee'
    omschrijvingkaart = 'kleur '+kleur


correct = juistantwoord == antwoordspeler

print('Juist' if correct else 'Fout',
      ': kaarten met ' + omschrijvingkaart,
      ' moeten ',
      'niet ' if juistantwoord == 'nee' else '',
      'gedraaid worden.',
      sep='')
