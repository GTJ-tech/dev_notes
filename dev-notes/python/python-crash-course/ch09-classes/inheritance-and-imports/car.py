"""A tiny module containing one Car class (imported by my-cars.py)."""

"""A tiny module containing one class."""
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def get_descriptive_name(self):
        return f"{self.year} {self.make} {self.model}".title()
