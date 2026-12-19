"""keys(), values(), items(), get() and setdefault() with notes from the shell."""

pupil={'pupil':'name','class':"2",'number':'4'}
pupil['pupil']
#for u in pupil.values():
#...     print(u)
#...
#name
#2
#4
#>>> for u in pupil.keys():
#...     print(u)
#...
#pupil
#class
#number
#>>> for u in pupil.items():
#...     print(u)
#...
#('pupil', 'name')
#('class', '2')
#('number', '4')
#>>>schoolItems = {'pens' : 5, 'pencils' : 2}
#>>> 'i am bringing ' + str(schoolItems.get('pens',0)) + 'pens'
#'i am bringing 5pens'
#>>> 'i am bringing ' + str(schoolItems.get('eggs',0)) + 'pens'
#'i am bringing 0pens'
#>>> 'i am bringing ' + str(schoolItems.get('eggs')) + 'pens'
#'i am bringing Nonepens'
#> spam = {'name': 'Pooka', 'age': 5}
#>>> spam.setdefault('color', 'black')
#'black'
#
#import pprint
#Press Ctrl + Shift + P Type Toggle Overtype Mode and press Enter
