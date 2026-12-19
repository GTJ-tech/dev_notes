"""9-12. Multiple Modules: User in user.py, Privileges + Admin in admin.py."""
from admin import Admin

admin = Admin("Alice", "Biya", 35, "Douala", "alice@example.com")
admin.greet_user()
admin.privileges.show_privileges()
