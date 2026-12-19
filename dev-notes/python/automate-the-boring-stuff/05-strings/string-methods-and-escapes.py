"""Escape characters, raw strings, slicing and the common string methods."""

Spam = "say hi to Bob\'s mother.\n bleach is the best show"
print(Spam)
print ("Hello there!\nHow are you?\nI\'m doing fine")
print(r'that is carol\'s cat.')

print(''' Dear Alice,

Eve's cat has been arrested for catnapping , cat burglary, and extortion.

sincerely,
Bob''')

print('Dear Alice , \n\nEve\'s cat has been arrested for catnapping, cat bulgary, and extortion.\n\nSincerely,\nBob')
""" this is a test program"""
spam = 'Hello World!'
print(spam[0])
print(spam[4])
print(spam[-1])
print(spam[0:5])
print(spam[:5])
print(spam[6:])

print("hello" in 'Hello World')

spam = 'hello world!'
spam = spam.upper()
print(spam)
spam = spam.lower()
print(spam)

print('How are you?')
feeling = input()
if feeling.lower() == 'great':
    print("i feel great too.")
else:
    print('I hope the rest of your day is good.')


spam = 'Hello world!'
print(spam.islower())
print(spam.isupper())

print("Hello".isupper())
print('abcd12345'.islower())
print("12345".islower())
print('12345'.isupper())

print('hello'.upper())
print('Hello'.upper().lower())
print('hello'.upper().lower().upper())
print("HELLO".lower())
print('hello'.lower().islower())


print('hello'.isalpha())
print('hello123'.isalpha())
print('hello123'.isalnum())
print('hello'.isalnum())
print('123'.isdecimal())
print('    '.isdecimal())
print('This Is Title ase'.istitle())
print('this is title case 123'.istitle())
print('this is not title case'.istitle())
print('this is not title case either'.istitle())

print('hello word!'.startswith('hello'))

print('hello world'.endswith('world!'))

print(',' .join(['cats','rats','bats']))
print(' '.join(['my','name','is','simon']))
print('ABC'.join(['my','name','is','simon']))

print('MyABCnameABCisABCSimon'.split('ABC'))

print('My name is Simon'.split('m'))


spam = ''' Dear Alice,
How Have you been? Iam fine.
There is a container in the fridge
that is labeled 'milk experiment ".

Please do not drink it.
sincerely,
Bob'''

print(spam.split('\n'))

print('Hello'.rjust(10))
print('Hello'.rjust(20))

print('Hello'.ljust(10))

print('Hello'.rjust(20,'*'))
print('Hello'.ljust(20,'-'))

print('Hello'.center(20))
print('Hello'.center(20,'='))


spam = "    Hello World    "
print(spam.strip())
print(spam.lstrip())
print(spam.rstrip())

spam = 'SpamSpamBaconSpamEggsSpamSpam'
print(spam.strip('ampS'))
