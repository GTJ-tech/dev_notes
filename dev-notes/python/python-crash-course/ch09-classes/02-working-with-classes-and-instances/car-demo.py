"""Section: Working with Classes and Instances (pages 162-166).

Covers: the Car class, a default attribute value, and the three ways of
modifying an attribute (directly, through a method, by incrementing).

NOTE: the book's printed code uses self.manufacturer in get_descriptive_name(),
which does not exist. The attribute is called self.make, so it is fixed here.
"""


class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0          # default value, not a parameter

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


print("=== The Car class ===")
my_new_car = Car('audi', 'a4', 2019)
print(my_new_car.get_descriptive_name())

print("\n=== Default value: odometer starts at 0 ===")
my_new_car.read_odometer()

print("\n=== 1) Modifying an attribute directly ===")
my_new_car.odometer_reading = 23
my_new_car.read_odometer()

print("\n=== 2) Modifying an attribute through a method ===")
my_new_car.update_odometer(40)
my_new_car.read_odometer()

print("\n=== 2b) The method refuses to roll the odometer back ===")
my_new_car.update_odometer(10)
my_new_car.read_odometer()

print("\n=== 3) Incrementing an attribute through a method ===")
my_used_car = Car('subaru', 'outback', 2015)
print(my_used_car.get_descriptive_name())

my_used_car.update_odometer(23_500)
my_used_car.read_odometer()

my_used_car.increment_odometer(100)
my_used_car.read_odometer()
