# Timothy Vaculik
# three restaurants with classes


class Restaurant:
    """Model a restaurant with OOP."""

    def __init__(self, restaurant_name, cuisine_type, location, price_range):
        """Initialize restaurant details."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.location = location
        self.price_range = price_range

    def describe_restaurant(self):
        print(f'The restaurant name is {self.restaurant_name}.')
        print(f'The cuisine type is {self.cuisine_type}.')
        print(f'The location is {self.location}.')
        print(f'The price range is {self.price_range}.')

    def open_restaurant(self):
        print(f'{self.restaurant_name} is now open!')

    def close_restaurant(self):
        print(f'{self.restaurant_name} is now closed!')


restaurant_1 = Restaurant('The Italian Table', 'Italian', 'Springfield', '$$')
restaurant_2 = Restaurant('Sushi Central', 'Japanese', 'Downtown', '$$$')
restaurant_3 = Restaurant('Taco Town', 'Mexican', 'Westside', '$')

for restaurant in (restaurant_1, restaurant_2, restaurant_3):
    restaurant.describe_restaurant()
    print()
