# pyrefly: ignore [missing-import]
import pygame
import random
from settings import *
from utils import load_image

class PowerUp(pygame.sprite.Sprite):
    """Base class for all powerups"""
    def __init__(self, type, road_speed):
        super().__init__()
        self.type = type
        self.speed = road_speed
        
        # Color coding for placeholders
        colors = {
            POWER_SHIELD: NEON_BLUE,
            POWER_BOOST: NEON_PINK,
            POWER_TIME: YELLOW,
            POWER_FUEL: GREEN
        }
        
        self.image = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(self.image, colors.get(type, WHITE), (15, 15), 15)
        pygame.draw.circle(self.image, WHITE, (15, 15), 15, 2) # Border
        
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(200, 570)
        self.rect.y = -50

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

class PowerUpManager:
    """Handles spawning and collecting powerups"""
    def __init__(self):
        self.powerups = pygame.sprite.Group()
        self.last_spawn_time = pygame.time.get_ticks()
        self.spawn_delay = 8000 # Every 8 seconds

    def spawn(self, road_speed):
        now = pygame.time.get_ticks()
        if now - self.last_spawn_time > self.spawn_delay:
            type = random.choice([POWER_SHIELD, POWER_BOOST, POWER_TIME, POWER_FUEL])
            new_powerup = PowerUp(type, road_speed)
            self.powerups.add(new_powerup)
            self.last_spawn_time = now

    def update(self):
        self.powerups.update()

    def draw(self, screen):
        self.powerups.draw(screen)

    def reset(self):
        self.powerups.empty()
        self.last_spawn_time = pygame.time.get_ticks()
