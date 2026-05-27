# pyrefly: ignore [missing-import]
import pygame
import os
from settings import IMAGES_DIR, SOUNDS_DIR

def load_image(name, scale=None):
    """Utility to load and scale images gracefully"""
    path = os.path.join(IMAGES_DIR, name)
    
    # Check if the file exists
    if not os.path.exists(path):
        print(f"Warning: Image {name} not found at {path}. Using placeholder.")
        # If scale is provided, use it for the placeholder, otherwise default to 50x50
        size = scale if scale else (50, 50)
        surf = pygame.Surface(size)
        surf.fill((255, 0, 255)) # Magenta placeholder
        return surf
    
    try:
        image = pygame.image.load(path).convert_alpha()
        if scale:
            image = pygame.transform.scale(image, scale)
        return image
    except Exception as e:
        print(f"Error loading image {name}: {e}")
        size = scale if scale else (50, 50)
        surf = pygame.Surface(size)
        surf.fill((255, 0, 255))
        return surf

def load_sound(name):
    """Utility to load sounds gracefully"""
    path = os.path.join(SOUNDS_DIR, name)
    if not os.path.exists(path):
        print(f"Warning: Sound {name} not found at {path}. Sound will be disabled.")
        return None
    try:
        return pygame.mixer.Sound(path)
    except Exception as e:
        print(f"Error loading sound {name}: {e}")
        return None
