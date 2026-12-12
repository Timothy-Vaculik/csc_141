# Timothy Vaculik
# city names with functions
# I think is is difficulty of 5/10

def city_country(city, country):
    """Return information about a city and its country."""
    return f"{city.title()}, {country.title()}"

pair_1 = city_country('Fallbrook', 'United States')
pair_2 = city_country('Toronto', 'Canada')
pair_3 = city_country('Tokyo', 'Japan')
