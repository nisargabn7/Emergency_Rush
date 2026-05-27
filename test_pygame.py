import pygame
print("Initializing Pygame...")
try:
    pygame.init()
    print("Pygame initialized successfully!")
    screen = pygame.display.set_mode((100, 100))
    print("Display mode set successfully!")
    pygame.quit()
except Exception as e:
    print(f"Error: {e}")
