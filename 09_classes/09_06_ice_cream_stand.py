# Timothy Vaculik
# Ice cream stand
# Difficultly Level: 7/10
class Restaurant:
    """Model a restuarant with OOP."""

    def __init__(self, restuarant_name, cuisine_type, location, price_range):
        """Initialize restuarant name and cuisine type."""
        self.restuarant_name = restuarant_name
        self.cuisine_type = cuisine_type
        self.location = location
        self.price_range = price_range

    def describe_restaurant(self):
        print(f'The restuarant name is {self.restuarant_name}.')
        print(f'The price range is {self.price_range}.')

    def open_restaurant(self):
        print(f'{self.restuarant_name} is now open!')

        class IceCreamStand(Restaurant):
            """Represent aspects of a restaurant, specific to an ice cream stand."""

            def __init__(self, restuarant_name, cuisine_type, location, price_range):
                """Initialize attributes of the parent class."""
                super().__init__(restuarant_name, cuisine_type, location, price_range)
                self.flavors = ['vanilla', 'chocolate', 'strawberry']

            def display_flavors(self):
                """Display a list of available flavors."""
                print("We have the following flavors available:")
                for flavor in self.flavors:
                    print(f"- {flavor}")