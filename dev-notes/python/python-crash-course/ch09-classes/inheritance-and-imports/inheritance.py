"""Inheritance: ElectricCar extends Car."""

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def get_descriptive_name(self):
        return f"{self.year} {self.make} {self.model}".title()
class ElectricCar(Car):          # child class: Car is the parent
    def __init__(self, make, model, year):
        super().__init__(make, model, year)   # parent sets up the shared attributes
        self.battery_size = 70                # something only electric cars have
    def describe_battery(self):
        print(f"This car has a {self.battery_size}-kWh battery.")

tesla = ElectricCar('tesla', 'model s', 2016)
print(tesla.get_descriptive_name())   # inherited from Car
tesla.describe_battery()              # defined in ElectricCar
