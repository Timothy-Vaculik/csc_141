# Timothy Vaculik
# Creating a user class with OOP and an Admin subclass with privileges
# Difficulty Level: 5/10

class Admin:
    """A simple attempt to model an admin user."""

    def __init__(self, first_name, last_name, age, location):
        """Initialize admin attributes."""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.age = age
        self.location = location.title()
        self.privileges = Privileges()

    def describe_admin(self):
        """Simulate an admin description."""
        print(
            f"{self.first_name} {self.last_name} is {self.age} years old "
            f"and lives in {self.location}."
        )

    def greet_admin(self):
        """Simulate greeting the admin."""
        print(f"Hello {self.first_name} {self.last_name}, welcome back!")


class Privileges:
    """A simple attempt to model privileges."""

    def __init__(self, privileges=None):
        """Initialize privileges attribute."""
        if privileges is None:
            privileges = [
                "can add post",
                "can delete post",
                "can ban user",
            ]
        self.privileges = privileges

    def show_privileges(self):
        """Simulate showing the privileges."""
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


admin_user = Admin("eric", "matthes", 30, "alaska")
admin_user.describe_admin()
admin_user.greet_admin()
admin_user.privileges.show_privileges()