"""if / elif / else with two conditions (name and age)."""

print('enter your name')
name=input()
print('enter your age')
age=int(input())
if name == "Junior" and age>=33 :
    print("hi, junior.")
elif age <=33:
    print("you are not junior.")
else :
    print("you are not ok")
