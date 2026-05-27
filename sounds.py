# pyrefly: ignore [missing-import]
import pygame
from utils import load_sound

class SoundManager:
    """
    Manages all sound effects for the game.
    Uses a try-except block to handle cases where no audio device is found.
    """
    def __init__(self):
        try:
            pygame.mixer.init()
            self.enabled = True
        except Exception as e:
            print(f"Sound Error: {e}. Audio disabled.")
            self.enabled = False
            
        self.siren = load_sound("siren.wav") if self.enabled else None
        self.crash = load_sound("crash.wav") if self.enabled else None
        self.success = load_sound("success.wav") if self.enabled else None
        self.pickup = load_sound("pickup.wav") if self.enabled else None

    def play_siren(self, loops=-1):
        if self.siren:
            self.siren.play(loops)

    def stop_siren(self):
        if self.siren:
            self.siren.stop()

    def play_crash(self):
        if self.crash:
            self.crash.play()

    def play_success(self):
        if self.success:
            self.success.play()

    def play_pickup(self):
        if self.pickup:
            self.pickup.play()
