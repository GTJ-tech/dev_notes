"""A scouter function that reacts to a random power level."""

import random

def scouter(power_level):
    if power_level > 8000:
        print("Nappa its over 8000")
    else :
        print("there is nothing to worry about")

GOKU = random.randint(1,90000)
scouter(GOKU)
