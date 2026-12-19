"""Using the global statement inside a function."""

def spam():
    global eggs
    eggs = "spam"
eggs = "global"
spam()
print(eggs)
