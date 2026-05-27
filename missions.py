# pyrefly: ignore [missing-import]
from settings import LEVEL_TARGETS

class MissionManager:
    """
    Manages level-specific objectives and progression.
    """
    def __init__(self):
        self.current_level = 1
        self.rescues_needed = LEVEL_TARGETS[1]
        self.rescues_made = 0
        self.is_mission_complete = False

    def reset_for_level(self, level):
        self.current_level = level
        self.rescues_needed = LEVEL_TARGETS.get(level, 20) # Default for safety
        self.rescues_made = 0
        self.is_mission_complete = False

    def register_save(self):
        """Returns True if mission target reached"""
        self.rescues_made += 1
        if self.rescues_made >= self.rescues_needed:
            self.is_mission_complete = True
            return True
        return False

    def get_progress_string(self):
        return f"{self.rescues_made} / {self.rescues_needed}"

    def get_target(self):
        return self.rescues_needed
