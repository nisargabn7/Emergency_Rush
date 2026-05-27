# pyrefly: ignore [missing-import]
import pygame
import os

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors (Modern Arcade Palette)
WHITE = (250, 250, 250)
BLACK = (10, 10, 20)
RED = (255, 50, 50)
GREEN = (50, 255, 100)
BLUE = (50, 150, 255)
YELLOW = (255, 255, 50)
GRAY = (40, 40, 50)
NEON_BLUE = (0, 255, 255)
NEON_PINK = (255, 0, 255)
DARK_NAVY = (15, 15, 35)
GOLD = (255, 215, 0)

# Progression System
LEVEL_TARGETS = {
    1: 3,  # Save 3 patients
    2: 5,  # Save 5 patients
    3: 7,  # Save 7 patients
    4: 10, # Save 10 patients
    5: 15  # Save 15 patients
}

LEVELS_COUNT = 5

# Scoring Values
POINTS_SAVE_PATIENT = 100
POINTS_FAST_DELIVERY = 50
POINTS_NEAR_MISS = 30
POINTS_CRASH_PENALTY = -25
POINTS_PATIENT_LOST = -50

# Rank Thresholds (Percentage of potential max score)
RANK_S = 85
RANK_A = 70
RANK_B = 50
RANK_C = 30

# Physics & Timing
FPS = 60
GAME_TIME_LIMIT = 60
COMBO_TIME_WINDOW = 3000

# Player & Road Dimensions
PLAYER_WIDTH = 45
PLAYER_HEIGHT = 85
ROAD_LEFT = 150
ROAD_RIGHT = 650
ROAD_CENTER = 400

# Game Physics & Movement
PLAYER_ACCEL = 0.6
PLAYER_FRICTION = 0.9
PLAYER_MAX_SPEED = 9
ROAD_SCROLL_SPEED_BASE = 5

# Mission & Difficulty
FUEL_CAPACITY = 100
FUEL_CONSUMPTION_RATE = 0.08

# Asset Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")
DATA_DIR = os.path.join(BASE_DIR, "data")
HIGHSCORE_FILE = os.path.join(DATA_DIR, "gamedata.json")

# Weather Types
WEATHER_CLEAR = "CLEAR"
WEATHER_RAIN = "RAIN"
WEATHER_FOG = "FOG"
WEATHER_NIGHT = "NIGHT"

# Powerups
POWER_SHIELD = "SHIELD"
POWER_BOOST = "BOOST"
POWER_TIME = "TIME"
POWER_FUEL = "FUEL"
