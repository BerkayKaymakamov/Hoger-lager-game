def bereken_schade(aanval, verdediging):
    return aanval - verdediging

schade = bereken_schade(8, 3)
vijandlevens = 12 - schade
print("Resterende levens:", vijandlevens)
