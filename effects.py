# pyrefly: ignore [missing-import]
import pygame
import random
import math
from settings import *

class Particle:
    """Individual particle in a system"""
    def __init__(self, x, y, color, speed_x, speed_y, life, size=3):
        self.x = x
        self.y = y
        self.color = color
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.life = life
        self.max_life = life
        self.size = size

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.life -= 1
        # Shrink over time
        current_size = max(0, int(self.size * (self.life / self.max_life)))
        return current_size

class FloatingText:
    """Animated text that rises and fades out"""
    def __init__(self, x, y, text, color, font):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.font = font
        self.life = 60 # 1 second
        self.vel_y = -1.5

    def update(self):
        self.y += self.vel_y
        self.life -= 1
        return self.life > 0

class SpeedLine:
    """Parallax streaks for high-speed effect"""
    def __init__(self):
        self.x = random.randint(150, 650)
        self.y = random.randint(-100, 0)
        self.speed = random.randint(15, 25)
        self.length = random.randint(20, 50)

    def update(self):
        self.y += self.speed
        return self.y < SCREEN_HEIGHT

class EffectManager:
    """Manages particles, screen shake, floating text, and speed lines"""
    def __init__(self):
        self.particles = []
        self.floating_texts = []
        self.speed_lines = []
        self.shake_intensity = 0
        self.shake_timer = 0

    def create_explosion(self, x, y, color, count=15):
        for _ in range(count):
            speed_x = random.uniform(-3, 3)
            speed_y = random.uniform(-3, 3)
            life = random.randint(20, 40)
            self.particles.append(Particle(x, y, color, speed_x, speed_y, life))

    def create_smoke(self, x, y):
        if random.random() < 0.3:
            speed_x = random.uniform(-0.5, 0.5)
            speed_y = random.uniform(-1, -0.5)
            life = random.randint(30, 60)
            self.particles.append(Particle(x, y, (150, 150, 150), speed_x, speed_y, life, 5))

    def create_floating_text(self, x, y, text, color, font):
        self.floating_texts.append(FloatingText(x, y, text, color, font))

    def trigger_shake(self, intensity, duration):
        self.shake_intensity = intensity
        self.shake_timer = duration

    def update(self, high_speed=False):
        # Update particles
        for p in self.particles[:]:
            p.update()
            if p.life <= 0: self.particles.remove(p)
        
        # Update floating texts
        for ft in self.floating_texts[:]:
            if not ft.update(): self.floating_texts.remove(ft)
        
        # Speed lines logic
        if high_speed:
            if len(self.speed_lines) < 10:
                self.speed_lines.append(SpeedLine())
        
        for sl in self.speed_lines[:]:
            if not sl.update(): self.speed_lines.remove(sl)
            
        # Update shake
        if self.shake_timer > 0: self.shake_timer -= 1
        else: self.shake_intensity = 0

    def get_shake_offset(self):
        if self.shake_timer > 0:
            return (random.randint(-self.shake_intensity, self.shake_intensity),
                    random.randint(-self.shake_intensity, self.shake_intensity))
        return (0, 0)

    def draw(self, screen, offset=(0, 0), player_pos=None):
        # Siren Lights
        if player_pos:
            siren_timer = pygame.time.get_ticks() % 400
            siren_col = (255, 0, 0, 80) if siren_timer < 200 else (0, 0, 255, 80)
            glow_surf = pygame.Surface((150, 150), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, siren_col, (75, 75), 60)
            screen.blit(glow_surf, (player_pos[0] - 75, player_pos[1] - 75))

        # Speed Lines
        for sl in self.speed_lines:
            pygame.draw.line(screen, (200, 200, 255, 100), (sl.x, sl.y), (sl.x, sl.y + sl.length), 1)

        # Particles
        for p in self.particles:
            pygame.draw.circle(screen, p.color, (int(p.x + offset[0]), int(p.y + offset[1])), 
                             max(1, int(p.size * (p.life / p.max_life))))
        
        # Floating texts
        for ft in self.floating_texts:
            surf = ft.font.render(ft.text, True, ft.color)
            alpha = int(255 * (ft.life / 60))
            surf.set_alpha(alpha)
            screen.blit(surf, (ft.x, ft.y))
