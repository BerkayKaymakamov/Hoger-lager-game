import random
inp = 0

while True:
    num = random.randint(1, 100)

    while inp != num:
        inp = input("kies een nummer 1-100 ")
        if inp > num:
            print("lager")