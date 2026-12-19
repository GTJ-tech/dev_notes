"""Magic 8-Ball using a function with if/elif."""

import random

def getAnswer(answerNumber):
    if answerNumber == 1:
        return 'IT is certain'
    elif answerNumber == 2:
        return 'it is decidedly so'
    elif answerNumber == 3:
        return 'yes'
    elif answerNumber == 4:
        return 'Reply hazy try again'
    elif answerNumber == 5:
        return 'Ask again later'
    elif answerNumber == 6:
        return 'Concentrate and ask again'
    elif answerNumber == 7:
        return 'My reply is no'
    elif answerNumber == 8:
        return 'Outlook not so good'
    elif answerNumber == 9:
        return 'Very doubtful'
r=random.randint(1,9)
fortune = getAnswer(r)
print(fortune)
