totaalappels = int(input())

totaalkisten = totaalappels // 20

totaalpalletten = totaalkisten // 35

overgeblevenkisten = totaalkisten % 35

appelsover = totaalappels % 20

#aantal volledige palletten
print(totaalpalletten)

#aantal volledige kisten met overgebleven appels
print(overgeblevenkisten)

#aantal appels dat finaal overblijft
print(appelsover)