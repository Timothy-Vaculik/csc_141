# Timothy Vaculik
# Alien Invasion Game
# Difficulty Level: 10/10

from pathlib import Path
import pygame
from pygame.sprite import Sprite


class Ship(Sprite):

    def __init__(self, ai_game):
        
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        ship_image_path = Path(__file__).resolve().parent / "images" / "ship.png"
        raw_image = pygame.image.load(ship_image_path)
        self.image = pygame.transform.smoothscale(raw_image, (60, 48))

        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self):
        
        if self.moving_right:
            self.x += self.settings.ship_speed
        if self.moving_left:
            self.x -= self.settings.ship_speed

        self.x = max(
            0,
            min(float(self.screen_rect.right - self.rect.width), self.x),
        )
        self.rect.x = round(self.x)

    def blitme(self):
        self.screen.blit(self.image, self.rect)