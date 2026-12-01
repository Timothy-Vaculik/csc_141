# Timothy Vaculik
# Admin Class
# Difficulty Level: 7/10

class Admin:
    """A simple attempt to model an admin user."""

    def __init__(self, first_name, last_name, age, location):
        """Initialize first name and last name attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.location = location

    def describe_admin(self):
        """Simulate an admin description."""
        print(f"{self.first_name} {self.last_name} is {self.age} years old and lives in {self.location}.")

    def greet_admin(self):
        """Simulate greeting the admin."""
        print(f"Hello {self.first_name} {self.last_name}, welcome back!")

class adminPrivileges:
    """A simple attempt to model admin privileges."""

    def __init__(self, privileges):
        """Initialize privileges attributes."""
        self.privileges = privileges

    def show_privileges(self):
        """Simulate showing the admin privileges."""
        print(f"Admin Privileges: {self.privileges}")

        eric = Admin('eric', 'matthes', 30, 'alaska')
        eric.describe_admin()
        eric.greet_admin()