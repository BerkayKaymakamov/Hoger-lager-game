import random

aanvallen = ["slag", "trap"]
aanval = random.choice(aanvallen)
schade = random.randint(1, 6)
print(aanval, "doet", schade, "schade.")
