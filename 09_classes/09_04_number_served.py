# Timothy Vaculik
# Number Served
# I think is is difficulty of 4/10
class Restaurant:
    """Model a restuarant with OOP."""

    def __init__(self, restuarant_name, cuisine_type, location, price_range):
        """Initialize restuarant name and cuisine type."""
        self.restuarant_name = restuarant_name
        self.cuisine_type = cuisine_type
        self.location = location
        self.price_range = price_range
        self.number_served = 0

    def describe_restaurant(self):
        print(f'The restuarant name is {self.restuarant_name}.')
        print(f'The price range is {self.price_range}.')

    def open_restaurant(self):
        print(f'{self.restuarant_name} is now open!')

    def set_number_served(self, number_served):
        """Set the number of customers that have been served."""
        self.number_served = number_served

    def increment_number_served(self, additional_customers):
        """Increment the number of customers served."""
        self.number_served += additional_customers