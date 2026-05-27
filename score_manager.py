# pyrefly: ignore [missing-import]
import json
import os
from settings import *

class ScoreManager:
    """
    Advanced Score Manager with breakdown tracking and ranking.
    """
    def __init__(self):
        self.score = 0
        self.high_score, self.low_score = self.load_scores()
        self.patients_saved = 0
        self.breakdown = {
            "saves": 0,
            "near_misses": 0,
            "crashes": 0,
            "fast_deliveries": 0
        }

    def reset_current_game(self):
        self.score = 0
        self.patients_saved = 0
        self.breakdown = {k: 0 for k in self.breakdown}

    def add_score(self, amount, category=None):
        self.score += amount
        if category in self.breakdown:
            self.breakdown[category] += 1
        
        # Ensure score doesn't go below zero
        if self.score < 0: self.score = 0

    def patient_saved(self, fast=False):
        self.patients_saved += 1
        self.add_score(POINTS_SAVE_PATIENT, "saves")
        if fast:
            self.add_score(POINTS_FAST_DELIVERY, "fast_deliveries")

    def register_near_miss(self):
        self.add_score(POINTS_NEAR_MISS, "near_misses")

    def register_crash(self):
        self.add_score(POINTS_CRASH_PENALTY, "crashes")

    def get_breakdown(self):
        return self.breakdown

    def load_scores(self):
        try:
            if os.path.exists(HIGHSCORE_FILE):
                with open(HIGHSCORE_FILE, 'r') as f:
                    data = json.load(f)
                    return data.get("high_score", 0), data.get("low_score", 0)
        except:
            pass
        return 0, 0

    def save_data(self):
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
            
        # Update low score (only if score is non-zero)
        if self.score > 0:
            if self.low_score == 0 or self.score < self.low_score:
                self.low_score = self.score
                
        try:
            os.makedirs(os.path.dirname(HIGHSCORE_FILE), exist_ok=True)
            with open(HIGHSCORE_FILE, 'w') as f:
                json.dump({
                    "high_score": self.high_score,
                    "low_score": self.low_score
                }, f)
        except:
            pass
