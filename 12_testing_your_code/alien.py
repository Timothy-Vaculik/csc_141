# Timothy Vaculik
# Alien Invasion Game
# Difficulty Level: 10/10

from pathlib import Path
import pygame
from pygame.sprite import Sprite


class Alien(Sprite):

    def __init__(self, ai_game):

        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        alien_image_path = Path(__file__).resolve().parent / "images" / "alien.png"
        raw_image = pygame.image.load(alien_image_path)
        self.image = pygame.transform.smoothscale(raw_image, (60, 48))
        
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x