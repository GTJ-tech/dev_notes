"""9-3. Users

A User class with first_name, last_name and other profile attributes,
describe_user() and greet_user() methods.
"""


class User:
    """A simple user profile."""

    def __init__(self, first_name, last_name, age, city, email):
        """Initialize the user's profile attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.city = city
        self.email = email

    def describe_user(self):
        """Print a summary of the user's information."""
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")
        print(f"Email: {self.email}")

    def greet_user(self):
        """Print a personalized greeting."""
        print(f"Hello, {self.first_name} {self.last_name}! Welcome back.")


user_1 = User("Junior", "Geukam", 25, "Douala", "junior@example.com")
user_2 = User("Marie", "Ngo", 30, "Yaounde", "marie@example.com")
user_3 = User("Paul", "Mbarga", 22, "Bafoussam", "paul@example.com")

for user in (user_1, user_2, user_3):
    user.describe_user()
    user.greet_user()
    print()
