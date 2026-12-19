"""Guess-the-number game with a Dragon Ball theme (7 balls, 6 tries)."""

#This is a guess the number game.
import random
Dragonball = random.randint(1,7)
print('Freezer took one of the Dragon balls ')
#ask the player to guess 6 times.
for guessesTaken in range(1,7):
    print('which one do you think he took.')
    guess = int (input())

    if guess < Dragonball:
        print('your guess is too low.')
    elif guess > Dragonball:
        print('your guess is too high.')
    else:
        break #this condition is the correct guess!

if guess == Dragonball:
    print('Good job you found the last dragonball after ' + str(guessesTaken) +  " tries oh yeah")
else:
    print("Nope. that was a fake i guess we will have to fight after all. It was ball number " + str(Dragonball))
