# Timothy Vaculik
# Alien Invasion Game
# Difficulty Level: 10/10

class GameStats:

    def __init__(self, the_game):
        self.settings = the_game.settings
        self.high_score = 0
        self.reset_stats()

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1