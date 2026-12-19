"""Password locker demo."""

#! python3
# password-locker.py - An insecure password locker program (learning demo).
# The passwords below are sample values from the book. Never store real passwords in code.
# Usage: python password-locker.py [account]

import sys
import pyperclip

PASSWORDS = {'email': 'Fj3l0k2n',
             'blog': 'V3ryC0nfus1ng',
             'luggage': '12345'}

if len(sys.argv) < 2:
    print('Usage: python password-locker.py [account] - copy account password')
    sys.exit()

account = sys.argv[1]

if account in PASSWORDS:
    pyperclip.copy(PASSWORDS[account])
    print('Password for ' + account + ' copied to clipboard.')
else:
    print('There is no account named ' + account)
