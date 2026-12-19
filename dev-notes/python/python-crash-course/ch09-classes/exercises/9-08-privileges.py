"""9-8. Privileges

A separate Privileges class; an Admin has a Privileges instance as attribute.
"""


class User:
    """A simple user profile."""

    def __init__(self, first_name, last_name, age, city, email):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.city = city
        self.email = email
        self.login_attempts = 0

    def describe_user(self):
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")
        print(f"Email: {self.email}")

    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}! Welcome back.")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


class Privileges:
    """The privileges of an administrator."""

    def __init__(self, privileges=None):
        """Store a list of privilege strings (with a sensible default)."""
        if privileges is None:
            privileges = ["can add post", "can delete post", "can ban user"]
        self.privileges = privileges

    def show_privileges(self):
        """List the set of privileges."""
        print("The administrator has these privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin(User):
    """An administrator is a special kind of user."""

    def __init__(self, first_name, last_name, age, city, email):
        super().__init__(first_name, last_name, age, city, email)
        self.privileges = Privileges()       # instance as an attribute


admin = Admin("Alice", "Biya", 35, "Douala", "alice@example.com")
admin.greet_user()
admin.privileges.show_privileges()
