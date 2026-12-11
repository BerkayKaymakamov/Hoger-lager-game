def bereken_schade(aanval, verdediging):
    return aanval - verdediging

def toon_schade(schade):
    print("Schade:", schade)

uitkomst = bereken_schade(8, 3)
toon_schade(uitkomst)
