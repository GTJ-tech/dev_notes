"""Early roadmap exercise: a menu with a converter and a guessing game."""

def run_converter():
    print(" 1.   temperature,     2.  distance,    3.  currency ")
    value = int(input("enter your value: "))
    if value == 1:
        x = float(input("enter temperature in celsius: "))
        y = x * 9 / 5 + 32
        print("the value in fahrenheit is ", y)
    elif value == 2:
        x = float(input("enter distance in meters: "))
        y = x / 1000
        print("the value in KM is ", y)
    elif value == 3:
        x = float(input("enter amount in FCFA: "))
        y = x / 650     # rough rate: about 650 FCFA for 1 dollar
        print("the value in dollars", y)
    else:
        print("choice does not exist")


def run_guessgame():
    attempts = 7
    while attempts > 0:
        guess = int(input("Enter your guess: "))
        if guess == 20:
            print("Congrats, you guessed it!")
            break
        elif guess < 20:
            print("Guess higher.")
        else:
            print("Guess lower.")

        attempts -= 1
    else:
        print("You are out of guesses!")


while True:
    print(" 1.   Convert,     2.  Guess   Game,    3.  Exit ")
    choice = int(input("enter your choice: "))
    if choice == 1:
        run_converter()
    elif choice == 2:
        run_guessgame()
    elif choice == 3:
        print("you exited")
        break
    else:
        print("choice does not exist")
