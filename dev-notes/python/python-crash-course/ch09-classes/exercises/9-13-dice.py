"""9-13. Dice

A Die class with a `sides` attribute (default 6) and roll_die().
"""
from random import randint


class Die:
    """A die with a configurable number of sides."""

    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        """Print a random number between 1 and the number of sides."""
        print(randint(1, self.sides), end=" ")


for sides in (6, 10, 20):
    die = Die(sides)
    print(f"Rolling a {sides}-sided die 10 times:")
    for roll_number in range(10):
        die.roll_die()
    print("\n")
