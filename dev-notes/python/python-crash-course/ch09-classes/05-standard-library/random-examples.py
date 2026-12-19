"""Section: The Python Standard Library (pages 180-181).

The book shows these in an interactive session (>>>); here they are in a file.
Results are random, so your output will differ from the book's.
"""
from random import randint, choice

# randint(a, b): random integer between a and b, both included
print("randint(1, 6) ->", randint(1, 6))

# choice(sequence): random element of a list or tuple
players = ['charles', 'martina', 'michael', 'florence', 'eli']
first_up = choice(players)
print("choice(players) ->", first_up)
