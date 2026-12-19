"""9-4. Number Served

Restaurant from 9-1 with a number_served attribute (default 0),
set_number_served() and increment_number_served().
"""


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0                      # default value

    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open. Come on in!")

    def set_number_served(self, number):
        """Set the number of customers served."""
        self.number_served = number

    def increment_number_served(self, increment):
        """Add the given number of customers to the total served."""
        self.number_served += increment


restaurant = Restaurant("Chez Maman", "Cameroonian")

# 1) Print the default value
print(f"Customers served: {restaurant.number_served}")

# 2) Change it directly and print again
restaurant.number_served = 12
print(f"Customers served: {restaurant.number_served}")

# 3) Use set_number_served()
restaurant.set_number_served(40)
print(f"Customers served: {restaurant.number_served}")

# 4) Use increment_number_served() (e.g. one day of business)
restaurant.increment_number_served(85)
print(f"Customers served after a busy day: {restaurant.number_served}")
