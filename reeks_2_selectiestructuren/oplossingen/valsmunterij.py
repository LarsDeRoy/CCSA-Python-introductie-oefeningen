eerste = input()
tweede = input()

if eerste == 'evenwicht': #7,8,9
    if tweede == 'evenwicht':
        n = 9
    elif tweede == 'links':
        n = 8
    else:
        n = 7
elif eerste == 'links': #4,5,6
    if tweede == 'evenwicht':
        n = 6
    elif tweede == 'links':
        n = 5
    else:
        n=4
else: #1,2,3
    if tweede == 'evenwicht':
        n = 3
    elif tweede == 'links':
        n = 2
    else:
        n = 1

print(f'muntstuk #{n} is vervalst')