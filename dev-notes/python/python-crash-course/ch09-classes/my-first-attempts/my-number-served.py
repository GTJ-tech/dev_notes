"""Restaurant with a number_served attribute (exercise 9-4)."""

class Restaurant():
    """A simple model of a restaurant."""
    def __init__(self, restaurant_name, cuisine_type):
        """Store the restaurant's name and the kind of food it serves."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0                  # default value
    def describe_restaurant(self):
        """Print the name and the cuisine type."""
        print(f"{self.restaurant_name.title()} serves {self.cuisine_type} food.")
    def open_restaurant(self):
        """Print a message saying the restaurant is open."""
        print(f"{self.restaurant_name.title()} is now open. Welcome!")
    def set_number_served(self, number_served):
        """Set the number of customers served to the given value."""
        self.number_served = number_served
    def increment_number_served(self, more_customers):
        """Add the given number of customers to the total served."""
        self.number_served += more_customers
restaurant = Restaurant('chez mama africa', 'cameroonian')
# 1. the default value
print(f"Customers served: {restaurant.number_served}")
# 2. change it directly
restaurant.number_served = 25
print(f"Customers served: {restaurant.number_served}")
# 3. change it through a method
restaurant.set_number_served(40)
print(f"Customers served: {restaurant.number_served}")
# 4. increment it through a method (one day of business)
restaurant.increment_number_served(15)
print(f"Customers served: {restaurant.number_served}")
