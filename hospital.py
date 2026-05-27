# pyrefly: ignore [missing-import]
import pygame
import random
from settings import *
from utils import load_image

class Hospital(pygame.sprite.Sprite):
    def __init__(self, road_speed):
        super().__init__()
        self.image = load_image("hospital.png", (90, 90))
        self.rect = self.image.get_rect()
        
        self.rect.centerx = random.randint(ROAD_LEFT + 100, ROAD_RIGHT - 100)
        self.rect.y = -150
        self.speed = road_speed

    def update(self):
        """Move the hospital down with the road"""
        self.rect.y += self.speed
        
        # If the hospital is missed, it stays 'active' until it leaves screen
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()
