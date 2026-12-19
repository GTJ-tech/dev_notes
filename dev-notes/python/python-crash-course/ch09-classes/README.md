# Python Crash Course (2nd ed.), Chapter 9: Classes

All the code of the chapter, from the examples to every "Try It Yourself"
exercise (9-1 to 9-15). Exercise 9-16 is reading only (pymotw.com).

## How to run
Open a terminal in the folder of the file, then:

    python file-name.py

Or run everything at once from this folder:

    python run-all.py

## Map
| Folder | Book section | Files |
|---|---|---|
| 01-creating-and-using-a-class | Creating and Using a Class | dog.py |
| 02-working-with-classes-and-instances | Working with Classes and Instances | car-demo.py |
| 03-inheritance | Inheritance | electric-car-demo.py (5 steps) |
| 04-importing-classes/a-multiple-classes-in-one-module | Importing Classes | car.py + 5 import styles |
| 04-importing-classes/b-module-into-module | Importing Classes | car.py, electric_car.py, my-cars.py, alias |
| 05-standard-library | The Python Standard Library | random-examples.py |
| exercises | Try It Yourself | 9-01 ... 9-15 |
| my-first-attempts | My own first versions of the examples and exercises | dog, restaurant, user, car, number served |
| inheritance-and-imports | My own test of inheritance and import styles | car.py, inheritance.py, my-cars.py |

Exercises 9-10, 9-11 and 9-12 are folders: run main.py inside each one.
Files such as car.py, electric_car.py, restaurant.py, users.py, user.py and admin.py
keep their original names because other files import them as modules.

## Fixes to the book's printed code
1. get_descriptive_name() uses self.manufacturer; the attribute is self.make.
2. Battery(battery_size=70) in the multi-class car.py makes get_range() crash
   (only 75 and 100 are handled); 75 is used.
