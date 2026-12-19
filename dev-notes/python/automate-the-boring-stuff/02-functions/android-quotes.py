"""Return a quote depending on an android number."""

import random

def getandroid(androidNumber):
    if androidNumber == 20:
        return 'can you feel fear'
    elif androidNumber == 18:
        return 'the washing machine'
    elif androidNumber == 19:
        return 'the ranger'
    elif androidNumber == 1:
        return "look at my perfect form its perfect"
    elif androidNumber == 13:
        return "thirteen dollar hair cut (red ribbon red neck)"
    elif androidNumber == 21:
        return 'absorbing energy'
    else:
        return "the Drink"


r = random.randint(12,22)
redribbon = getandroid(r)
print(redribbon)
