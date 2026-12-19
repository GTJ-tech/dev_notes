"""9-6. Ice Cream Stand

IceCreamStand inherits from Restaurant (version from 9-4).
"""


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open. Come on in!")

    def set_number_served(self, number):
        self.number_served = number

    def increment_number_served(self, increment):
        self.number_served += increment


class IceCreamStand(Restaurant):
    """An ice cream stand is a specific kind of restaurant."""

    def __init__(self, restaurant_name, cuisine_type="dessert"):
        """Initialize the parent class, then add the flavors list."""
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = []

    def display_flavors(self):
        """Display all the flavors available."""
        print(f"\nFlavors available at {self.restaurant_name}:")
        for flavor in self.flavors:
            print(f"- {flavor}")


stand = IceCreamStand("Frosty's")
stand.flavors = ["vanilla", "chocolate", "strawberry", "mango"]

stand.describe_restaurant()      # inherited method
stand.display_flavors()
