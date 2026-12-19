"""9-15. Lottery Analysis

How many draws until my ticket wins? The order of the four items does not
matter, so a ticket is compared as a set.
"""
from random import sample

pool = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'a', 'b', 'c', 'd', 'e')
my_ticket = {3, 7, 'a', 'c'}

attempts = 0
while True:
    attempts += 1
    draw = set(sample(pool, 4))           # 4 different items from the pool
    if draw == my_ticket:
        break

print(f"My ticket: {sorted(my_ticket, key=str)}")
print(f"It took {attempts} draws to win.")
print("(There are 1365 possible tickets, so the average is about 1365 draws.)")
