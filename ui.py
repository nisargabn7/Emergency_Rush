# pyrefly: ignore [missing-import]
import pygame
import math
from settings import *

class Button:
    def __init__(self, x, y, width, height, text, font, color=NEON_BLUE):
        self.rect = pygame.Rect(x - width//2, y, width, height)
        self.text = text
        self.font = font
        self.color = color
        self.hovered = False
        self.glow = 0

    def update(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)
        self.glow = min(255, self.glow + 15) if self.hovered else max(0, self.glow - 15)

    def draw(self, screen):
        # Draw Glow
        if self.glow > 0:
            for i in range(5):
                alpha = (self.glow // (i+1))
                pygame.draw.rect(screen, (*self.color, alpha), self.rect.inflate(i*4, i*4), 2, border_radius=15)

        # Draw Base
        bg_color = (DARK_NAVY[0]+10, DARK_NAVY[1]+10, DARK_NAVY[2]+20)
        pygame.draw.rect(screen, bg_color, self.rect, border_radius=10)
        border_c = WHITE if self.hovered else self.color
        pygame.draw.rect(screen, border_c, self.rect, 2, border_radius=10)
        
        txt_c = WHITE if self.hovered else self.color
        surf = self.font.render(self.text, True, txt_c)
        screen.blit(surf, surf.get_rect(center=self.rect.center))

class UI:
    def __init__(self, screen):
        self.screen = screen
        try:
            self.font_title = pygame.font.SysFont("Orbitron", 72, bold=True)
            self.font_main = pygame.font.SysFont("Orbitron", 32)
            self.font_small = pygame.font.SysFont("Orbitron", 20)
            self.font_stat = pygame.font.SysFont("Consolas", 24)
        except:
            self.font_title = pygame.font.SysFont("Arial", 72, bold=True)
            self.font_main = pygame.font.SysFont("Arial", 32)
            self.font_small = pygame.font.SysFont("Arial", 20)
            self.font_stat = pygame.font.SysFont("Arial", 24)
            
        self.menu_buttons = [
            Button(SCREEN_WIDTH//2, 300, 320, 60, "START MISSION", self.font_main),
            Button(SCREEN_WIDTH//2, 380, 320, 60, "INSTRUCTIONS", self.font_main),
            Button(SCREEN_WIDTH//2, 460, 320, 60, "EXIT GAME", self.font_main, RED)
        ]

    def draw_text(self, text, font, color, x, y, center=False, shadow=True, right_align=False):
        surf = font.render(text, True, color)
        rect = surf.get_rect()
        if center:
            rect.center = (x, y)
        elif right_align:
            rect.right = x
            rect.top = y
        else:
            rect.left = x
            rect.top = y

        if shadow:
            s = font.render(text, True, BLACK)
            s_rect = s.get_rect()
            if center:
                s_rect.center = (x+2, y+2)
            elif right_align:
                s_rect.right = x+2
                s_rect.top = y+2
            else:
                s_rect.left = x+2
                s_rect.top = y+2
            self.screen.blit(s, s_rect)
        self.screen.blit(surf, rect)

    def draw_hud(self, score, rescues, level, health, fuel, timer, has_patient, distance, target_count):
        # Top HUD Bar (Glass Effect)
        glass_surf = pygame.Surface((SCREEN_WIDTH, 120), pygame.SRCALPHA)
        pygame.draw.rect(glass_surf, (10, 10, 30, 200), (0, 0, SCREEN_WIDTH, 120))
        self.screen.blit(glass_surf, (0, 0))
        pygame.draw.line(self.screen, NEON_BLUE, (0, 120), (SCREEN_WIDTH, 120), 2)

        # 1. Mission & Progress (Left)
        pygame.draw.rect(self.screen, (30, 30, 60, 150), (20, 15, 260, 90), border_radius=15)
        pygame.draw.rect(self.screen, NEON_BLUE, (20, 15, 260, 90), 1, border_radius=15)
        self.draw_text(f"MISSION: LEVEL {level}", self.font_small, NEON_BLUE, 35, 25)
        
        # Mission Progress Bar
        bar_w = 230
        pygame.draw.rect(self.screen, GRAY, (35, 50, bar_w, 8), border_radius=4)
        progress = min(1.0, rescues / target_count)
        pygame.draw.rect(self.screen, GREEN, (35, 50, bar_w * progress, 8), border_radius=4)
        self.draw_text(f"RESCUES: {rescues} / {target_count}", self.font_small, WHITE, 35, 65)

        # 2. Objective Indicator (Center)
        obj_msg = "DELIVER PATIENT!" if has_patient else "FIND PATIENT!"
        obj_col = YELLOW if has_patient else GREEN
        self.draw_text(obj_msg, self.font_main, obj_col, SCREEN_WIDTH//2, 35, center=True)
        self.draw_text(f"DISTANCE: {int(distance)}m", self.font_small, WHITE, SCREEN_WIDTH//2, 75, center=True)

        # 3. Stats & Bars (Right)
        pygame.draw.rect(self.screen, (30, 30, 60, 150), (520, 15, 260, 90), border_radius=15)
        pygame.draw.rect(self.screen, NEON_PINK, (520, 15, 260, 90), 1, border_radius=15)
        
        self.draw_text(f"SCORE: {score}", self.font_small, NEON_PINK, 535, 25)
        time_c = RED if timer < 10 else YELLOW
        self.draw_text(f"TIME: {int(timer)}s", self.font_small, time_c, 535, 50)

        # Health & Fuel Bars
        # Health (Red)
        pygame.draw.rect(self.screen, GRAY, (535, 75, 100, 6), border_radius=3)
        pygame.draw.rect(self.screen, RED, (535, 75, (health/100)*100, 6), border_radius=3)
        self.draw_text("HP", self.font_small, RED, 640, 68)
        
        # Fuel (Blue)
        pygame.draw.rect(self.screen, GRAY, (535, 90, 100, 6), border_radius=3)
        pygame.draw.rect(self.screen, BLUE, (535, 90, (fuel/100)*100, 6), border_radius=3)
        self.draw_text("FUEL", self.font_small, BLUE, 640, 83)

    def draw_score_breakdown(self, breakdown, total_score, high_score, low_score, time_spent, y_offset=150):
        panel_rect = pygame.Rect(180, y_offset, 440, 360)
        pygame.draw.rect(self.screen, (10, 10, 30, 230), panel_rect, border_radius=20)
        pygame.draw.rect(self.screen, NEON_BLUE, panel_rect, 2, border_radius=20)
        
        self.draw_text("MISSION BREAKDOWN", self.font_main, NEON_BLUE, 400, y_offset + 25, True)
        
        y = y_offset + 70
        stats = [
            ("Patients Saved", breakdown['saves'], POINTS_SAVE_PATIENT, GREEN),
            ("Fast Deliveries", breakdown['fast_deliveries'], POINTS_FAST_DELIVERY, YELLOW),
            ("Near Misses", breakdown['near_misses'], POINTS_NEAR_MISS, NEON_PINK),
            ("Crashes", breakdown['crashes'], POINTS_CRASH_PENALTY, RED)
        ]
        
        for label, count, val, col in stats:
            self.draw_text(f"{label}:", self.font_stat, WHITE, 200, y)
            self.draw_text(f"{count} x {val}", self.font_stat, col, 600, y, right_align=True)
            y += 30
            
        pygame.draw.line(self.screen, GRAY, (200, y+5), (600, y+5), 1)
        y += 18
        
        self.draw_text(f"Session Time: {int(time_spent)}s", self.font_small, WHITE, 200, y)
        self.draw_text(f"High Score: {high_score}", self.font_small, GOLD, 200, y + 22)
        self.draw_text(f"Low Score: {low_score}", self.font_small, RED, 200, y + 44)
        
        self.draw_text(f"FINAL SCORE: {total_score}", self.font_main, GOLD, 600, y + 25, right_align=True)

    def draw_victory_screen(self, score, rescues, rank, breakdown, high_score, low_score, time_spent):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 20, 240))
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text("CONGRATULATIONS!", self.font_title, GOLD, SCREEN_WIDTH//2, 40, True)
        self.draw_text(f"CITY RESCUE HERO (RANK {rank})", self.font_main, WHITE, SCREEN_WIDTH//2, 105, True)
        
        self.draw_score_breakdown(breakdown, score, high_score, low_score, time_spent, y_offset=150)
        
        self.draw_text("PRESS SPACE TO RETURN TO MENU", self.font_small, GRAY, SCREEN_WIDTH//2, 545, True)

    def draw_splash(self):
        self.screen.fill(BLACK)
        self.draw_text("PREPARING EMERGENCY SYSTEMS...", self.font_main, NEON_BLUE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2, True)
        pygame.draw.rect(self.screen, GRAY, (SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2 + 50, 300, 10), border_radius=5)
        # Animated loading bar (simple)
        progress = (pygame.time.get_ticks() % 2000) / 2000
        pygame.draw.rect(self.screen, NEON_BLUE, (SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2 + 50, 300 * progress, 10), border_radius=5)

    def draw_menu(self, high_score):
        self.screen.fill(BLACK)
        # Background Grid
        for i in range(0, SCREEN_WIDTH, 40):
            pygame.draw.line(self.screen, (20, 20, 40), (i, 0), (i, SCREEN_HEIGHT))
        for j in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(self.screen, (20, 20, 40), (0, j), (SCREEN_WIDTH, j))
            
        self.draw_text("EMERGENCY RUSH", self.font_title, NEON_BLUE, SCREEN_WIDTH//2, 120, True)
        self.draw_text("ARCADE RESCUE PRO", self.font_main, WHITE, SCREEN_WIDTH//2, 190, True)
        self.draw_text(f"CITY RECORD: {high_score}", self.font_small, NEON_PINK, SCREEN_WIDTH//2, 240, True)
        
        m_pos = pygame.mouse.get_pos()
        for b in self.menu_buttons:
            b.update(m_pos)
            b.draw(self.screen)

    def draw_game_over(self, score, rescues, breakdown, high_score, low_score, time_spent):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((20, 0, 0, 230))
        self.screen.blit(overlay, (0, 0))
        self.draw_text("MISSION FAILED", self.font_title, RED, SCREEN_WIDTH//2, 40, True)
        self.draw_score_breakdown(breakdown, score, high_score, low_score, time_spent, y_offset=150)
        self.draw_text("SPACE: RETRY | ESC: MENU", self.font_small, GRAY, SCREEN_WIDTH//2, 545, True)

    def draw_pause(self, breakdown, score, high_score, low_score, time_spent):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        self.draw_text("PAUSED", self.font_title, YELLOW, SCREEN_WIDTH//2, 40, True)
        self.draw_score_breakdown(breakdown, score, high_score, low_score, time_spent, y_offset=150)

    def draw_background(self, image, y_pos):
        self.screen.blit(image, (0, y_pos))
        self.screen.blit(image, (0, y_pos - SCREEN_HEIGHT))
        # Enhanced Road Textures (Simple markings)
        for i in range(-1, 7):
            y = (i * 150) + (y_pos % 150)
            pygame.draw.rect(self.screen, (255, 255, 255, 100), (300, y, 5, 60))
            pygame.draw.rect(self.screen, (255, 255, 255, 100), (400, y, 5, 60))
            pygame.draw.rect(self.screen, (255, 255, 255, 100), (500, y, 5, 60))

    def draw_direction_arrow(self, player_rect, target_rect):
        if not target_rect: return
        center_x = SCREEN_WIDTH // 2
        if target_rect.y < player_rect.y:
            pts = [(center_x, 130), (center_x-15, 150), (center_x+15, 150)]
            pygame.draw.polygon(self.screen, YELLOW, pts)
        else:
            pts = [(center_x, SCREEN_HEIGHT-20), (center_x-15, SCREEN_HEIGHT-40), (center_x+15, SCREEN_HEIGHT-40)]
            pygame.draw.polygon(self.screen, YELLOW, pts)

    def draw_instructions(self):
        self.screen.fill(BLACK)
        self.draw_text("OPERATOR MANUAL", self.font_title, NEON_BLUE, SCREEN_WIDTH//2, 80, True)
        
        steps = [
            "1. STEER with ARROW KEYS or WASD",
            "2. RESCUE Green Patients to start mission",
            "3. DELIVER to Blue Hospitals ASAP",
            "4. AVOID Traffic! Crashes damage Integrity",
            "5. BE FAST! Score multiplier for speed",
            "6. COMPLETE all missions to become a Hero"
        ]
        
        for i, s in enumerate(steps):
            self.draw_text(s, self.font_stat, WHITE, SCREEN_WIDTH//2, 200 + (i * 45), True)
            
        self.draw_text("PRESS ESC TO RETURN", self.font_small, GRAY, SCREEN_WIDTH//2, 530, True)
