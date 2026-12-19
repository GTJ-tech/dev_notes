"""A module containing the Privileges and Admin classes."""

from user import User          # Admin needs its parent class


class Privileges:
    """The privileges of an administrator."""

    def __init__(self, privileges=None):
        if privileges is None:
            privileges = ["can add post", "can delete post", "can ban user"]
        self.privileges = privileges

    def show_privileges(self):
        print("The administrator has these privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin(User):
    """An administrator is a special kind of user."""

    def __init__(self, first_name, last_name, age, city, email):
        super().__init__(first_name, last_name, age, city, email)
        self.privileges = Privileges()
