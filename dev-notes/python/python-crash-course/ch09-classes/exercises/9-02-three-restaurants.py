"""9-2. Three Restaurants

Three different instances of the Restaurant class from 9-1.
"""


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open. Come on in!")


restaurant_1 = Restaurant("Chez Maman", "Cameroonian")
restaurant_2 = Restaurant("Pizza Roma", "Italian")
restaurant_3 = Restaurant("Sakura House", "Japanese")

restaurant_1.describe_restaurant()
restaurant_2.describe_restaurant()
restaurant_3.describe_restaurant()
