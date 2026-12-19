"""9-7. Admin

Admin inherits from User (version from 9-5) and has a privileges list.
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


class Admin(User):
    """An administrator is a special kind of user."""

    def __init__(self, first_name, last_name, age, city, email):
        super().__init__(first_name, last_name, age, city, email)
        self.privileges = [
            "can add post",
            "can delete post",
            "can ban user",
        ]

    def show_privileges(self):
        """List the administrator's set of privileges."""
        print(f"Privileges of {self.first_name} {self.last_name}:")
        for privilege in self.privileges:
            print(f"- {privilege}")


admin = Admin("Alice", "Biya", 35, "Douala", "alice@example.com")
admin.greet_user()               # inherited from User
admin.show_privileges()
