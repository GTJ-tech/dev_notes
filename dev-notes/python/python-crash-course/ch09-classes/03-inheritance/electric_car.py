"""Section: Inheritance (pages 167-173).

Each step of the section is a numbered block below, in book order:
  1) simple child class using super()
  2) attributes and methods specific to the child class
  3) overriding a parent method
  4) instances as attributes (Battery class)
  5) adding get_range() to Battery

NOTE: get_descriptive_name() uses self.make (the book prints self.manufacturer,
which is a typo).
"""


class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        self.odometer_reading += miles

    def fill_gas_tank(self):
        """Fill the gas tank (used to show method overriding)."""
        print("Gas tank is full.")


# ---------------------------------------------------------------
# 1) The simplest child class: it just calls super().__init__()
# ---------------------------------------------------------------
class SimpleElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """Initialize attributes of the parent class."""
        super().__init__(make, model, year)


print("=== 1) Child class that works like Car ===")
my_tesla = SimpleElectricCar('tesla', 'model s', 2019)
print(my_tesla.get_descriptive_name())


# ---------------------------------------------------------------
# 2) Attributes and methods specific to the child class
# ---------------------------------------------------------------
class ElectricCarV2(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery_size = 75

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")


print("\n=== 2) Attributes and methods of the child class ===")
my_tesla = ElectricCarV2('tesla', 'model s', 2019)
print(my_tesla.get_descriptive_name())
my_tesla.describe_battery()


# ---------------------------------------------------------------
# 3) Overriding a method from the parent class
# ---------------------------------------------------------------
class ElectricCarV3(ElectricCarV2):
    """Electric car that overrides fill_gas_tank()."""

    def fill_gas_tank(self):
        """Electric cars don't have gas tanks."""
        print("This car doesn't need a gas tank!")


print("\n=== 3) Overriding a parent method ===")
Car('toyota', 'corolla', 2018).fill_gas_tank()      # parent version
ElectricCarV3('tesla', 'model s', 2019).fill_gas_tank()   # child version


# ---------------------------------------------------------------
# 4) Instances as attributes: a separate Battery class
# ---------------------------------------------------------------
class BatteryV1:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=75):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")


class ElectricCarV4(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = BatteryV1()          # a Battery instance as attribute


print("\n=== 4) Instance as an attribute ===")
my_tesla = ElectricCarV4('tesla', 'model s', 2019)
print(my_tesla.get_descriptive_name())
my_tesla.battery.describe_battery()


# ---------------------------------------------------------------
# 5) Final version: Battery gets get_range()
# ---------------------------------------------------------------
class Battery:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=75):
        self.battery_size = battery_size

    def describe_battery(self):
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 75:
            range = 260
        elif self.battery_size == 100:
            range = 315

        print(f"This car can go about {range} miles on a full charge.")


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()


print("\n=== 5) Final version with get_range() ===")
my_tesla = ElectricCar('tesla', 'model s', 2019)
print(my_tesla.get_descriptive_name())
my_tesla.battery.describe_battery()
my_tesla.battery.get_range()
