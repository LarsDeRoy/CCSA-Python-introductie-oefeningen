def ggd(a,b):
    minimum = min(a,b)
    maximum = max(a,b)
    rest = maximum%minimum
    return minimum if rest == 0 else ggd(minimum,rest)