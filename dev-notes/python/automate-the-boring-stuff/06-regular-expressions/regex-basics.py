"""Regular expression basics: groups, pipes, ?, *, +, {}, findall(), character classes, anchors, wildcards and sub()."""

import re


phoneNumbeRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
mo = phoneNumbeRegex.search('my number is 415-555-4242.')
print('Phone number found: ' + mo.group())

phoneNumbeRegex = re.compile(r'(\d\d\d)-(\d\d\d-\d\d\d\d)')
mo= phoneNumbeRegex.search('My phone number is 415-555-4242.')
print(mo.group(1))
print(mo.group(2))
print(mo.group(0))

heroRegex = re.compile(r'Batman|Tina Fey')
mo1 = heroRegex.search('Batman and Tina Fey.')
print(mo1.group())

mo2 = heroRegex.search('Tina Fey and Batman')
print(mo2.group())

batRegex = re.compile(r'Bat(man|mobile|copter|bat)')
mo = batRegex.search('Batmobile lost a wheel')
print(mo.group())
print(mo.group(1))

batRegex = re.compile(r'Bat(wo)?man')
mo1 = batRegex.search('The Adventures of Batman')
print(mo1.group())

mo2 = batRegex.search('The Adventures of Batwoman')
print(mo2.group())

phoneRegex = re.compile(r'(\d\d\d-)?\d\d\d\d')
mo1 = phoneRegex.search('My number is 415-555-4242')
print(mo1.group())
mo2 = phoneRegex.search('My number is 555-4242')
print(mo2.group())

batRegex = re.compile(r'Bat(wo)*man')

mo1 = batRegex.search('The Adventures of Batman')
print(mo1.group())

mo2 = batRegex.search('The Adventures of Batwoman')
print(mo2.group())

mo3 = batRegex.search('The Adventures of Batwowowowoman')
print(mo3.group())

haRegex = re.compile(r'(Ha){3}')
mo1 = haRegex.search('HaHaHa')
print(mo1.group())
mo2 = haRegex.search('Ha')
print( mo2 == None)

greedyHaRegex = re.compile(r'(Ha){3,5}')
mo1 = greedyHaRegex.search('HaHaHaHaHa')
print(mo1.group())

nongreedyHaRegex = re.compile(r'(Ha){3,5}?')
mo2 = nongreedyHaRegex.search('HaHaHaHaHa')
print(mo2.group())

#fithoria

phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
mo = phoneNumRegex.search('Cell: 415-555-9999 Work: 212-555-0000')
print( mo.group())

phoneNumbeRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
mo2 = phoneNumbeRegex.findall('cell: 415-555-9999 work:212-555-0000')
print(mo2)

phoneNumbeRegex = re.compile(r'(\d\d\d)-(\d\d\d)-(\d\d\d\d)')
mo2 = phoneNumbeRegex.findall('cell: 415-555-9999 work:212-555-0000')
print(mo2)

xmasRegex = re.compile(r'\d+\s\w+')
mo2 =xmasRegex.findall('12 drummers, 11 pipers, 10 lords, 9 ladies, 8 maids, 7 swans, 6 geese, 5 rings, 4 birds, 3 hens, 2 doves, 1 partridge')
print(mo2)

vowelRegex = re.compile(r'[aeiouAEIOU]')
mo1=vowelRegex.findall('RoboCop eats baby food. BABY FOOD.')
print(mo1)

consonantRegex = re.compile(r'[^aeiouAEIOU]')
mo1=consonantRegex.findall('RoboCop eats baby food. BABY FOOD.')
print(mo1)

beginsWithHello = re.compile(r'^Hello')
mo2=beginsWithHello.search('Hello world!')

mo1=beginsWithHello.search('He said hello.') == None
print(mo1,mo2)

endsWithNumber = re.compile(r'\d$')
mo1=endsWithNumber.search('Your number is 42')

mo2=endsWithNumber.search('Your number is forty two.') == None
print(mo1,mo2)

wholeStringIsNum = re.compile(r'^\d+$')
wholeStringIsNum.search('1234567890')

wholeStringIsNum.search('12345xyz67890') == None
wholeStringIsNum.search('12  34567890') == None


beginsWithHello = re.compile(r'^Hello')
mo1=beginsWithHello.search('Hello world!')
mo2=beginsWithHello.search('He said hello.') == None
print(mo1,mo2)

atRegex = re.compile(r'.at')
mo1=atRegex.findall('The cat in the hat sat on the flat mat.')
print(mo1)

nameRegex = re.compile(r'First Name: (.*) Last Name: (.*)')
mo = nameRegex.search('First Name: Al Last Name: Sweigart')
print(mo.group(1))
print(mo.group(2))

nongreedyRegex = re.compile(r'<.*?>')
mo = nongreedyRegex.search('<To serve man> for dinner.>')
print(mo.group())
greedyRegex = re.compile(r'<.*>')
mo = greedyRegex.search('<To serve man> for dinner.>')
print(mo.group())

noNewlineRegex = re.compile('.*')
mo1 =noNewlineRegex.search('Serve the public trust.\nProtect the innocent. \nUphold the law.').group()

newlineRegex = re.compile('.*', re.DOTALL)
mo2 =newlineRegex.search('Serve the public trust.\nProtect the innocent. \nUphold the law.').group()

print(mo1,mo2)

robocop = re.compile(r'robocop', re.I)
mo1=robocop.search('RoboCop is part man, part machine, all cop.').group()

mo2=robocop.search('ROBOCOP protects the innocent.').group()

mo3=robocop.search('Al, why does your programming book talk about robocop so much?').group()

print(mo1,mo2,mo3)

namesRegex = re.compile(r'Agent \w+')
mo1=namesRegex.sub('CENSORED', 'Agent Alice gave the secret documents to Agent Bob.')
print(mo1)
