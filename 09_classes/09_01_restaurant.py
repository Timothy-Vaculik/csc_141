# Timothy Vaculik
# Making albums
# I think is is difficulty of 4/10

class Restaurant:
    """ Model a restaurant """

def __init__(self, restaurant_name, cuisine_type, location, price_range):
        """ Initialize restaurant name and cuisine type """
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.location = location
        self.price_range = price_range

def describe_restaurant(self):
    print(f'The restuarant name is {self.restaurant_name}.')
    print(f'The price range is {self.price_range}.')