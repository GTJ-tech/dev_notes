"""My first Restaurant class (exercises 9-1 and 9-2)."""

class Restaurant:
    """A simple attempt to model a restaurant"""
    def __init__(self,restaurants_name,cuisine_type):
        """initialize name and type attributes"""
        self.restaurants_name=restaurants_name
        self.cuisine_type=cuisine_type

    def describe_restaurant(self):
        """print a description of the restaurant"""
        print(f"{self.restaurants_name} is a restaurant!")
        print(f"{self.cuisine_type} makes Cameroonian Cuisine")

    def open_restaurant(self):
        """The restaurant is open"""
        print(f"{self.restaurants_name} is OPEN!!!")


my_restaurant = Restaurant("Junior","Bafan")

print(f"My restaurant's name is {my_restaurant.restaurants_name}.")
print(f"My restaurant cuisine type is from {my_restaurant.cuisine_type} ")
my_restaurant.describe_restaurant()
your_restaurant = Restaurant("Geukam","Bafan")

print(f"My restaurant's name is {your_restaurant.restaurants_name}.")
print(f"My restaurant cuisine type is from {your_restaurant.cuisine_type} ")
your_restaurant.describe_restaurant()

our_restaurant = Restaurant("Tientcheu","Bafan")

print(f"My restaurant's name is {our_restaurant.restaurants_name}.")
print(f"My restaurant cuisine type is from {our_restaurant.cuisine_type}. ")
our_restaurant.describe_restaurant()
