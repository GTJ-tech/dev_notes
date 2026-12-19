"""9-1. Restaurant

A Restaurant class that stores restaurant_name and cuisine_type, with
describe_restaurant() and open_restaurant() methods.
"""


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant name and cuisine type."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Print the two pieces of information about the restaurant."""
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        """Print a message saying the restaurant is open."""
        print(f"{self.restaurant_name} is open. Come on in!")


restaurant = Restaurant("Chez Maman", "Cameroonian")

# Print the two attributes individually
print(f"Restaurant name: {restaurant.restaurant_name}")
print(f"Cuisine type: {restaurant.cuisine_type}")

# Call both methods
restaurant.describe_restaurant()
restaurant.open_restaurant()
