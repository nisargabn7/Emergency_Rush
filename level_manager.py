class LevelManager:
    def __init__(self):
        self.level = 1
        self.traffic_speed = 3
        self.spawn_rate = 1500 # ms
        self.goal_patients = 3

    def update_difficulty(self, patients_saved):
        """
        Increases difficulty based on the number of patients saved.
        Level 1: Slow traffic, easier missions.
        Level 2: Medium traffic (after 5 saves).
        Level 3: Heavy traffic and faster cars (after 10 saves).
        """
        if patients_saved >= 10:
            self.level = 3
            self.traffic_speed = 8
            self.spawn_rate = 700 # Faster spawning
        elif patients_saved >= 5:
            self.level = 2
            self.traffic_speed = 5
            self.spawn_rate = 1100
        else:
            self.level = 1
            self.traffic_speed = 3
            self.spawn_rate = 1500

    def reset(self):
        """Resets difficulty for a new game session"""
        self.level = 1
        self.traffic_speed = 3
        self.spawn_rate = 1500
