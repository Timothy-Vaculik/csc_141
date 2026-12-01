# Timothy Vaculik
# Ice cream stand
# Difficultly Level: 6/10

class User:
    """A simple attempt to model a user."""

    def __init__(self, first_name, last_name, age, location):
        """Initialize user attributes."""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.age = age
        self.location = location.title()
        self.login_attempts = 0

    def describe_user(self):
        """Display a summary of the user's information."""
        print(
            f"{self.first_name} {self.last_name} is {self.age} years old "
            f"and lives in {self.location}."
        )

    def greet_user(self):
        """Print a personalized greeting to the user."""
        print(f"Hello {self.first_name} {self.last_name}, welcome back!")

    def increment_login_attempts(self):
        """Increment login_attempts by 1."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset login_attempts to 0."""
        self.login_attempts = 0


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