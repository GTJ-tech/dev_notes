"""Comma Code (practice project): join list items as "a, b and c"."""

def commacode(items):
  if len(items) == 0:
    return ""
  if len(items) == 1:
    return str(items[0])

  result = ""
  for i in range(len(items)):
    if i == 0:
      result += str(items[i])
    elif i == len(items) - 1:
      result += " and " + str(items[i])
    else:
      result += ", " + str(items[i])

  return result


spam = ["apples", "bananas", "tofu", "cats"]
print(commacode(spam))
