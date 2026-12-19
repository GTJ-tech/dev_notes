"""The in / not in operators with a list of pets."""

myPets = ['zophie','pooka','fat-tail']
print('enter a pet name:')
name = input()
if name not in myPets:
    print('I do not have a pet named ' + name)
else:
    print(name +' is my pet.')

# spam.index
#spam.append
# spam.insert(1, 'chicken')
#spam.remove('bat')
#spam.sort()
# 'howdy' in ['hello', 'hi', 'howdy', 'heyas']
#'howdy' not in spam
#items
