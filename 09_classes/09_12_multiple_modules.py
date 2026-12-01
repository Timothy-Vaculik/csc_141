# Timothy Vaculik
# Admin Module
# Difficulty Level: 9/10
class User:
    """Represent a simple user."""

    def __init__(self, first_name, last_name, age, location):
        """Initialize user attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.location = location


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
        """Display the privileges."""
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin(User):
    """A special kind of user with administrative privileges."""

    def __init__(self, first_name, last_name, age, location):
        """Initialize attributes of the parent class, then privileges."""
        super().__init__(first_name, last_name, age, location)
        self.privileges = Privileges()