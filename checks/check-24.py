def schade(kracht):
    return kracht * 2

def beurt(levens, kracht):
    return levens - schade(kracht)

print(beurt(10, 3))
