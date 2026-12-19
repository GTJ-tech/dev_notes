"""9-14. Lottery

Pick 4 random items from a tuple of 10 numbers and 5 letters.
"""
from random import choice

pool = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'a', 'b', 'c', 'd', 'e')

winning_ticket = []
while len(winning_ticket) < 4:
    pulled = choice(pool)
    if pulled not in winning_ticket:      # no repeats on one ticket
        winning_ticket.append(pulled)

print(f"Any ticket matching these four numbers or letters wins a prize: "
      f"{winning_ticket}")
