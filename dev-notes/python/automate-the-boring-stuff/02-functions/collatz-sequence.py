"""Collatz sequence (practice project)."""

def collatz(number):
    if number % 2 == 0:
        return number // 2
    return 3 * number + 1


while True:
    try:
        value = int(input("Enter a positive whole number: "))
        if value > 0:
            break
    except ValueError:
        pass
    print("Please enter a valid positive whole number!")

while value != 1:
    value = collatz(value)
    print(value)
