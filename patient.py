# pyrefly: ignore [missing-import]
import pygame
import random
from settings import *
from utils import load_image

class Patient(pygame.sprite.Sprite):
    def __init__(self, road_speed):
        super().__init__()
        self.image = load_image("patient.png", (40, 40))
        self.rect = self.image.get_rect()
        
        self.rect.x = random.randint(ROAD_LEFT + 20, ROAD_RIGHT - 60)
        self.rect.y = -100
        self.speed = road_speed

    def update(self):
        """Move the patient down with the road"""
        self.rect.y += self.speed
        
        # If the patient goes off screen without being picked up, remove them
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()
