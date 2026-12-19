"""Working with paths: os.path.join(), os.getcwd() and os.chdir()."""

import os

print(os.path.join('usr', 'bin', 'spam'))

myFiles = ['account.txt', 'details.csv', 'invite.docx']
for filename in myFiles:
    print(os.path.join('C:\\asweigart', filename))

print(os.getcwd())
os.chdir(os.path.expanduser('~'))   # move to the home folder (works on every system)
print(os.getcwd())
