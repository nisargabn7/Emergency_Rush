# pyrefly: ignore [missing-import]
import pygame
import random
from settings import *
from utils import load_image

class Vehicle(pygame.sprite.Sprite):
    """
    Advanced traffic vehicle with AI behavior.
    Some vehicles can change lanes or vary their speed.
    """
    def __init__(self, speed):
        super().__init__()
        # Randomly choose a car type
        types = ["car.png", "car_red.png", "car_blue.png", "truck.png"]
        v_type = random.choice(types)
        
        # Adjust size based on type
        size = (40, 80)
        if "truck" in v_type: size = (50, 100)
        
        self.image = load_image(v_type, size)
        self.rect = self.image.get_rect()
        
        # Lanes: 200, 300, 400, 500
        self.lanes = [200, 300, 400, 500]
        self.current_lane = random.choice(self.lanes)
        self.rect.centerx = self.current_lane
        self.rect.y = -100
        
        # Randomize speed around base traffic speed
        self.speed = speed + random.uniform(-1, 2)
        
        # AI: Lane change probability
        self.change_lane_chance = random.uniform(0.001, 0.003)
        self.target_lane = self.current_lane

    def update(self):
        self.rect.y += self.speed
        
        if random.random() < self.change_lane_chance and self.target_lane == self.current_lane:
            idx = self.lanes.index(self.current_lane)
            possible = []
            if idx > 0: possible.append(self.lanes[idx-1])
            if idx < len(self.lanes)-1: possible.append(self.lanes[idx+1])
            if possible: self.target_lane = random.choice(possible)
        
        if self.rect.centerx < self.target_lane:
            self.rect.x += 2
            if self.rect.centerx >= self.target_lane: self.rect.centerx = self.target_lane; self.current_lane = self.target_lane
        elif self.rect.centerx > self.target_lane:
            self.rect.x -= 2
            if self.rect.centerx <= self.target_lane: self.rect.centerx = self.target_lane; self.current_lane = self.target_lane
        
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

    def draw_headlights(self, screen):
        # Headlight glow
        glow_c = (255, 255, 150, 60)
        # Left
        pygame.draw.circle(screen, glow_c, (self.rect.left + 8, self.rect.bottom + 5), 10)
        # Right
        pygame.draw.circle(screen, glow_c, (self.rect.right - 8, self.rect.bottom + 5), 10)

class VehicleManager:
    """Manages all traffic vehicles on the road"""
    def __init__(self):
        self.vehicles = pygame.sprite.Group()
        self.last_spawn_time = pygame.time.get_ticks()

    def spawn_vehicle(self, speed, spawn_rate):
        now = pygame.time.get_ticks()
        if now - self.last_spawn_time > spawn_rate:
            new_vehicle = Vehicle(speed)
            # Avoid spawning overlapping cars
            if not pygame.sprite.spritecollideany(new_vehicle, self.vehicles):
                self.vehicles.add(new_vehicle)
                self.last_spawn_time = now

    def update(self):
        self.vehicles.update()

    def draw(self, screen):
        for v in self.vehicles:
            v.draw_headlights(screen)
        self.vehicles.draw(screen)

    def reset(self):
        self.vehicles.empty()
        self.last_spawn_time = pygame.time.get_ticks()
