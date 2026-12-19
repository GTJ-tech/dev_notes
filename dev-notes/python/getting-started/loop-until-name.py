"""Keep asking until the right text is typed."""

name = ''
while name != 'your name':
    print('Please type your name.')
    name = input()
print('Thank you!')
