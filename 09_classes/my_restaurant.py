import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

Restaurant = getattr(__import__("restaurant"), "Restaurant")

favorite_spot = Restaurant("oak street bistro", "bistro")
favorite_spot.describe_restaurant()
favorite_spot.open_restaurant()