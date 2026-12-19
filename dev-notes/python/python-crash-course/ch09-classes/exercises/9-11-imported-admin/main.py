"""9-11. Imported Admin: User, Privileges and Admin live in one module."""
from users import Admin

admin = Admin("Alice", "Biya", 35, "Douala", "alice@example.com")
admin.greet_user()
admin.privileges.show_privileges()
