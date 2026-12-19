"""Input validation with isdecimal() and isalnum()."""

while True:
    print('Enter your age:')
    age = input()
    if age.isdecimal():
        break
    print('please enter a number for your age.')

while True:
    print('select a new password(letters and numbers only): ')
    password = input()
    if password.isalnum():
        break
    print('passwords can only have letters and numbers.')
