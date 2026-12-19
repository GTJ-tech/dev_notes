"""A scouter function that returns a message for a random power level."""

import random


def scouter(powerlevel):
    if powerlevel > 500000:
        return 'prince vegeta'
    return 'vegeta'


Vegeta = random.randint(1, 1000000)
print(scouter(Vegeta))
