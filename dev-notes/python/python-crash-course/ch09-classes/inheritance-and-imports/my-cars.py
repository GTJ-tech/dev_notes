"""Three ways to import a class from a module."""

from car import Car                                    # style 1: one class
import car                                              # style 2: the whole module
from car import Car as C                               # style 3: with a nickname
a = Car('audi', 'a4', 2016)
b = car.Car('volkswagen', 'beetle', 2016)    # note the "car." in front
c = C('toyota', 'corolla', 2015)
for vehicle in (a, b, c):
    print(vehicle.get_descriptive_name())
