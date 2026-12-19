"""First program: ask a name and an age, then do a little arithmetic."""

print("what is your name ?")
myName=input()
print("welcome to python 101, " + myName)
print(len(myName))
print("how old are you ?")
myAge=input()
print("You are: " + myAge + ", ok good?")
print("you will be " + str(int(myAge) + 2) + " in 2 years")
