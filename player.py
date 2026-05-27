# pyrefly: ignore [missing-import]
import pygame
import math
from settings import *
from utils import load_image

# Enhanced Physics for "Arcade Feel"
ACCELERATION = 1.2
FRICTION = 0.92
MAX_SPEED = 10
TILT_MAX = 8

class Player(pygame.sprite.Sprite):
    """
    Upgraded Arcade Player with snappy controls and dynamic tilt.
    """
    def __init__(self):
        super().__init__()
        self.original_image = load_image("ambulance.png", (PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image = self.original_image
        self.rect = self.image.get_rect(center=(ROAD_CENTER, SCREEN_HEIGHT - 100))
        
        # Physics state
        self.vel_x = 0
        self.angle = 0
        
        # Game stats
        self.health = 100
        self.fuel = FUEL_CAPACITY
        self.has_patient = False
        
        # Power-up states
        self.shield_active = False
        self.shield_timer = 0
        self.boost_active = False
        self.boost_timer = 0

    def reset(self):
        self.rect.center = (ROAD_CENTER, SCREEN_HEIGHT - 100)
        self.vel_x = 0
        self.angle = 0
        self.health = 100
        self.fuel = FUEL_CAPACITY
        self.has_patient = False
        self.shield_active = False
        self.boost_active = False

    def apply_powerup(self, type):
        if type == POWER_SHIELD:
            self.shield_active = True
            self.shield_timer = 300 # 5 seconds
        elif type == POWER_BOOST:
            self.boost_active = True
            self.boost_timer = 180
            self.max_speed = PLAYER_MAX_SPEED * 1.5
        elif type == POWER_FUEL:
            self.fuel = min(FUEL_CAPACITY, self.fuel + 30)
        elif type == POWER_TIME:
            return "TIME_BONUS"
        return None

    def update(self):
        keys = pygame.key.get_pressed()
        
        # Snappy Arcade Movement
        input_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            input_x = -ACCELERATION
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            input_x = ACCELERATION
            
        self.vel_x += input_x
        self.vel_x *= FRICTION # Natural drift
        
        # Limit speed
        if self.vel_x > MAX_SPEED: self.vel_x = MAX_SPEED
        if self.vel_x < -MAX_SPEED: self.vel_x = -MAX_SPEED
        
        self.rect.x += self.vel_x

        # Road boundaries
        if self.rect.left < ROAD_LEFT:
            self.rect.left = ROAD_LEFT
            self.vel_x = 0
        if self.rect.right > ROAD_RIGHT:
            self.rect.right = ROAD_RIGHT
            self.vel_x = 0

        # Fuel consumption
        if self.fuel > 0:
            self.fuel -= FUEL_CONSUMPTION_RATE
            if self.boost_active:
                self.fuel -= FUEL_CONSUMPTION_RATE

        # Powerup timers
        if self.shield_timer > 0:
            self.shield_timer -= 1
        else:
            self.shield_active = False

        if self.boost_timer > 0:
            self.boost_timer -= 1
        else:
            self.boost_active = False

        # Tilt animation
        tilt = -self.vel_x * 2
        self.image = pygame.transform.rotate(self.original_image, tilt)
        self.rect = self.image.get_rect(center=self.rect.center)
