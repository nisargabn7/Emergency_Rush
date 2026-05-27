# pyrefly: ignore [missing-import]
import pygame
import random
from settings import *

class WeatherManager:
    """Handles dynamic weather effects like rain, fog, and night mode"""
    def __init__(self, screen):
        self.screen = screen
        self.current_weather = WEATHER_CLEAR
        
        # Rain setup
        self.rain_drops = []
        for _ in range(100):
            self.rain_drops.append([random.randint(0, SCREEN_WIDTH), 
                                   random.randint(0, SCREEN_HEIGHT), 
                                   random.randint(5, 15)])

        # Fog/Night overlays
        self.fog_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.night_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.night_surf.fill((0, 0, 30, 180)) # Dark blue semi-transparent

    def change_weather(self, weather_type):
        self.current_weather = weather_type

    def update(self):
        if self.current_weather == WEATHER_RAIN:
            for drop in self.rain_drops:
                drop[1] += drop[2] # Move down
                if drop[1] > SCREEN_HEIGHT:
                    drop[1] = random.randint(-20, 0)
                    drop[0] = random.randint(0, SCREEN_WIDTH)

    def draw(self):
        if self.current_weather == WEATHER_RAIN:
            for drop in self.rain_drops:
                pygame.draw.line(self.screen, (150, 150, 255), (drop[0], drop[1]), 
                                (drop[0], drop[1] + 5), 1)
        
        elif self.current_weather == WEATHER_FOG:
            self.fog_surf.fill((200, 200, 200, 100)) # Grey semi-transparent
            self.screen.blit(self.fog_surf, (0, 0))
            
        elif self.current_weather == WEATHER_NIGHT:
            self.screen.blit(self.night_surf, (0, 0))
            # Draw a light circle around the ambulance in the future?
