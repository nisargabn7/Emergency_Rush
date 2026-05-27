# pyrefly: ignore [missing-import]
import pygame
import sys
import os
import random
import math

from settings import *
from player import Player
from vehicles import VehicleManager
from patient import Patient
from hospital import Hospital
from collision import check_collisions
from score_manager import ScoreManager
from level_manager import LevelManager
from ui import UI
from sounds import SoundManager
from utils import load_image

# New Advanced Modules
from effects import EffectManager
from weather import WeatherManager
from missions import MissionManager
from powerups import PowerUpManager

class Game:
    """
    Main Game Orchestrator for the Professional Emergency Rush Project.
    """
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Emergency Rush: Professional Edition")
        self.clock = pygame.time.Clock()
        
        # State Management
        self.state = "SPLASH"
        self.state_timer = 0
        self.level = 1
        
        # Core Managers
        self.score_mgr = ScoreManager()
        self.mission_mgr = MissionManager()
        self.vehicle_mgr = VehicleManager()
        self.powerup_mgr = PowerUpManager()
        self.effect_mgr = EffectManager()
        self.weather_mgr = WeatherManager(self.screen)
        self.ui = UI(self.screen)
        self.sounds = SoundManager()
        
        # Entities
        self.player = Player()
        self.patients = pygame.sprite.Group()
        self.hospitals = pygame.sprite.Group()
        
        # Background
        self.road_img = load_image("road.png", (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.road_y = 0
        
        # Stats
        self.combo = 1
        self.last_save_time = 0
        self.total_time_spent = 0

    def calculate_rank(self):
        score = self.score_mgr.score
        if score > 5000: return "S"
        if score > 3000: return "A"
        if score > 1500: return "B"
        return "C"

    def reset_game(self, full_reset=True):
        if full_reset:
            self.level = 1
            self.score_mgr.reset_current_game()
            self.total_time_spent = 0
        
        self.mission_mgr.reset_for_level(self.level)
        self.player.reset()
        self.vehicle_mgr.reset()
        self.powerup_mgr.reset()
        self.patients.empty()
        self.hospitals.empty()
        self.mission_timer = GAME_TIME_LIMIT
        
        # Initial Weather
        self.weather_mgr.change_weather(WEATHER_CLEAR)

    def spawn_patient(self):
        if len(self.patients) == 0 and not self.player.has_patient:
            self.patients.add(Patient(ROAD_SCROLL_SPEED_BASE + self.level))

    def spawn_hospital(self):
        if len(self.hospitals) == 0:
            self.hospitals.add(Hospital(ROAD_SCROLL_SPEED_BASE + self.level))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.score_mgr.save_data()
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                m_pos = pygame.mouse.get_pos()
                if self.state == "MENU":
                    if self.ui.menu_buttons[0].rect.collidepoint(m_pos):
                        self.reset_game()
                        self.state = "PLAYING"
                    elif self.ui.menu_buttons[1].rect.collidepoint(m_pos):
                        self.state = "INSTRUCTIONS"
                    elif self.ui.menu_buttons[2].rect.collidepoint(m_pos):
                        pygame.quit()
                        sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                        self.state = "PLAYING"
                elif self.state == "INSTRUCTIONS":
                    if event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                elif self.state == "PLAYING":
                    if event.key == pygame.K_ESCAPE:
                        self.state = "PAUSED"
                elif self.state == "PAUSED":
                    if event.key == pygame.K_ESCAPE:
                        self.state = "PLAYING"
                elif self.state == "LEVEL_COMPLETE":
                    if event.key == pygame.K_SPACE:
                        self.level += 1
                        if self.level > LEVELS_COUNT:
                            self.state = "RESULTS"
                            self.score_mgr.save_data()
                        else:
                            self.reset_game(full_reset=False)
                            self.state = "PLAYING"
                elif self.state in ["GAME_OVER", "RESULTS"]:
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                        self.state = "PLAYING"
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"

    def update_logic(self):
        if self.state == "SPLASH":
            self.state_timer += 1
            if self.state_timer > 120: self.state = "MENU"
            return

        if self.state != "PLAYING": return

        dt = self.clock.get_time() / 1000.0
        self.mission_timer -= dt
        self.total_time_spent += dt
        
        if self.mission_timer <= 0 or self.player.health <= 0:
            self.state = "GAME_OVER"
            self.score_mgr.save_data()

        scroll_speed = ROAD_SCROLL_SPEED_BASE + self.level
        if self.player.boost_active: scroll_speed *= 1.5
        self.road_y += scroll_speed
        if self.road_y >= SCREEN_HEIGHT: self.road_y = 0

        self.player.update()
        self.vehicle_mgr.update()
        self.vehicle_mgr.spawn_vehicle(scroll_speed, max(500, 1500 - (self.level * 200)))
        self.patients.update()
        self.hospitals.update()
        self.powerup_mgr.update()
        self.powerup_mgr.spawn(scroll_speed)
        
        if not self.player.has_patient: self.spawn_patient()
        else: self.spawn_hospital()

        # Near Miss Logic
        for v in self.vehicle_mgr.vehicles:
            if not hasattr(v, 'near_missed'): v.near_missed = False
            if not v.near_missed and abs(self.player.rect.centerx - v.rect.centerx) < 65 and abs(self.player.rect.centery - v.rect.centery) < 100:
                v.near_missed = True
                self.score_mgr.register_near_miss()
                self.effect_mgr.create_floating_text(self.player.rect.x, self.player.rect.y - 20, f"+{POINTS_NEAR_MISS} NEAR MISS", NEON_PINK, self.ui.font_small)

        self.effect_mgr.update(high_speed=self.player.boost_active)
        self.weather_mgr.update()
        
        # Collisions
        col_type, entity = check_collisions(
            self.player, self.vehicle_mgr.vehicles, 
            self.patients, self.hospitals, self.powerup_mgr.powerups
        )
        
        if col_type == "CRASH":
            self.effect_mgr.trigger_shake(15, 20)
            self.effect_mgr.create_explosion(self.player.rect.centerx, self.player.rect.top, RED)
            self.score_mgr.register_crash()
            self.player.health -= 20
            self.effect_mgr.create_floating_text(self.player.rect.x, self.player.rect.y, f"{POINTS_CRASH_PENALTY} CRASH", RED, self.ui.font_small)
            
        elif col_type == "PICKUP":
            self.player.has_patient = True
            self.effect_mgr.create_floating_text(self.player.rect.x, self.player.rect.y, "PATIENT SECURED", GREEN, self.ui.font_small)
            self.spawn_hospital()
            self.mission_timer += 5
            
        elif col_type == "DELIVERY":
            entity.kill()
            self.player.has_patient = False
            is_fast = self.mission_timer > 30
            self.score_mgr.patient_saved(fast=is_fast)
            self.effect_mgr.create_floating_text(self.player.rect.x, self.player.rect.y, "+100 SAVED", YELLOW, self.ui.font_main)
            if is_fast:
                self.effect_mgr.create_floating_text(self.player.rect.x, self.player.rect.y - 30, "+50 FAST!", GOLD, self.ui.font_small)
            
            if self.mission_mgr.register_save():
                self.state = "LEVEL_COMPLETE"
                    
        elif col_type == "POWERUP":
            self.player.apply_powerup(entity.type)
            self.effect_mgr.create_floating_text(self.player.rect.x, self.player.rect.y, f"{entity.type}!", NEON_BLUE, self.ui.font_small)

    def render(self):
        shake_offset = self.effect_mgr.get_shake_offset()
        self.ui.draw_background(self.road_img, self.road_y)
        
        if self.state == "SPLASH":
            self.ui.draw_splash()
        elif self.state == "MENU":
            self.ui.draw_menu(self.score_mgr.high_score)
        elif self.state == "INSTRUCTIONS":
            self.ui.draw_instructions()
        elif self.state in ["PLAYING", "PAUSED", "LEVEL_COMPLETE"]:
            self.vehicle_mgr.draw(self.screen)
            
            # Glow Effect
            glow_size = 50 + int(math.sin(pygame.time.get_ticks() * 0.01) * 10)
            if self.player.has_patient:
                for h in self.hospitals: pygame.draw.circle(self.screen, (100, 100, 255, 100), h.rect.center, glow_size, 3)
            else:
                for p in self.patients: pygame.draw.circle(self.screen, (100, 255, 100, 100), p.rect.center, glow_size, 3)

            self.patients.draw(self.screen)
            self.hospitals.draw(self.screen)
            self.powerup_mgr.draw(self.screen)
            self.screen.blit(self.player.image, (self.player.rect.x + shake_offset[0], 
                                               self.player.rect.y + shake_offset[1]))
            
            # Siren & Particles
            self.effect_mgr.draw(self.screen, shake_offset, self.player.rect.center)
            
            # Weather
            self.weather_mgr.draw()
            
            # HUD
            target = None
            if self.player.has_patient:
                if len(self.hospitals) > 0: target = list(self.hospitals)[0].rect
            else:
                if len(self.patients) > 0: target = list(self.patients)[0].rect
            
            dist = 0
            if target: dist = math.sqrt((self.player.rect.centerx - target.centerx)**2 + (self.player.rect.centery - target.centery)**2)
            
            self.ui.draw_hud(
                self.score_mgr.score, self.mission_mgr.rescues_made, 
                self.level, self.player.health, self.player.fuel,
                self.mission_timer, self.player.has_patient, dist, self.mission_mgr.get_target()
            )
            
            self.ui.draw_direction_arrow(self.player.rect, target)

            if self.state == "PAUSED":
                self.ui.draw_pause(
                    self.score_mgr.get_breakdown(), self.score_mgr.score,
                    self.score_mgr.high_score, self.score_mgr.low_score, self.total_time_spent
                )
            if self.state == "LEVEL_COMPLETE":
                self.ui.draw_level_complete(self.level, self.score_mgr.score)
        elif self.state == "GAME_OVER":
            self.ui.draw_game_over(
                self.score_mgr.score, self.score_mgr.patients_saved, self.score_mgr.get_breakdown(),
                self.score_mgr.high_score, self.score_mgr.low_score, self.total_time_spent
            )
        elif self.state == "RESULTS":
            self.ui.draw_victory_screen(
                self.score_mgr.score, self.score_mgr.patients_saved, self.calculate_rank(),
                self.score_mgr.get_breakdown(), self.score_mgr.high_score, self.score_mgr.low_score, self.total_time_spent
            )

        pygame.display.flip()

    def run(self):
        while True:
            self.handle_events()
            self.update_logic()
            self.render()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = Game()
    game.run()
