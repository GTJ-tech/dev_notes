"""My first User class (exercise 9-3)."""

class User:
    """A simple attempt to model a user account"""
    def __init__(self,first_name,last_name,email,phone_number):
        """initialize name and type attributes"""
        self.first_name=first_name
        self.last_name=last_name
        self.email = email
        self.phone_number=phone_number


    def describe_user(self):
        """simulate a user  description"""
        print(f"{self.first_name} this is your user first name")
        print(f"{self.last_name} this is your user last name")
        print(f"{self.email} this is your user email")
        print(f"{self.phone_number} this is your user phone number")

    def open_account(self):
        """The user account is open"""
        print(f"The {self.first_name} this account is  OPEN!!!")


my_user = User("Junior", "Tientcheu", "junior@example.com", "600000000")

print(f"My first name is {my_user.first_name}.")
print(f"My last name is {my_user.last_name} ")
print(f"{my_user.email} this is your user email")
print(f"{my_user.phone_number} this is your user phone number")
my_user.open_account()
my_user.describe_user()
