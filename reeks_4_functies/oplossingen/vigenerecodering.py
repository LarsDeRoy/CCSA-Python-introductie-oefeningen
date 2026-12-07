def codeer(t:str, s:str):
    indexsleutel = 0
    gecodeerd = ''
    for i in range(0,len(t)):
        if t[i]>='A' and t[i]<='Z':
            # print((ord(t[i])-ord('A')))
            # print((ord(t[i])-ord('A'))+(ord(s[indexsleutel])-ord('A'))%26)
            nieuwkarakter = chr(((ord(t[i])-ord('A'))+(ord(s[indexsleutel])-ord('A')))%26+ord('A'))
        else:
            nieuwkarakter = t[i]
        gecodeerd += nieuwkarakter
        indexsleutel = (indexsleutel + 1)%len(s)
    return gecodeerd

def decodeer(t:str, s:str):
    indexsleutel = 0
    gedecodeerd = ''
    for i in range(0,len(t)):
        if t[i]>='A' and t[i]<='Z':
            # print((ord(t[i])-ord('A')))
            # print((ord(t[i])-ord('A'))-(ord(s[indexsleutel])-ord('A'))%26)
            nieuwkarakter = chr(((ord(t[i])-ord('A'))-(ord(s[indexsleutel])-ord('A')))%26+ord('A'))
        else:
            nieuwkarakter = t[i]
        gedecodeerd += nieuwkarakter
        indexsleutel = (indexsleutel + 1)%len(s)
    return gedecodeerd