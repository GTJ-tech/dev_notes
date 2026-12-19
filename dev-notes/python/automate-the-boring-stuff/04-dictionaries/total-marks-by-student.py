"""Nested dictionaries: total marks of each pupil in Class 6."""

class6 = {'james': {'math': 5, 'english': 4, 'science': 3},
          'jane': {'math': 4, 'english': 5, 'science': 4},
          'john': {'math': 3, 'english': 4, 'science': 5}}


def totalMarks(students, name):
    return sum(students[name].values())


print('Total marks of students:')
print(' - James         ' + str(totalMarks(class6, 'james')))
print(' - Jane          ' + str(totalMarks(class6, 'jane')))
print(' - John          ' + str(totalMarks(class6, 'john')))
