# Emergency Rush: Ambulance Rescue Game

A fast-paced Python game built with Pygame for a college project.

## Overview
In **Emergency Rush**, you play as an ambulance driver tasked with picking up patients and delivering them to the hospital. Navigate through busy traffic, manage your time, and save as many lives as possible!

## Features
- **Dynamic Traffic System**: Vehicles spawn with increasing speed and frequency.
- **Mission-based Gameplay**: Random patient and hospital spawning.
- **Difficulty Levels**: Traffic gets heavier as you save more patients.
- **High Score Persistence**: Scores are saved to `data/highscore.json`.
- **UI & HUD**: Real-time display of health, score, time, and level.

## Requirements
- Python 3.x
- Pygame

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the game:
   ```bash
   python main.py
   ```

## Controls
- **Arrow Keys**: Move Ambulance
- **Space**: Start Game / Restart
- **P**: Pause / Resume
- **I**: Instructions
- **Esc**: Return to Menu
- **Q**: Quit

## Project Structure (Modular Architecture)
The project is organized into separate modules to follow professional coding standards and make it easy to maintain:

- **`main.py`**: The entry point. Handles game states and coordinates between managers.
- **`settings.py`**: A central location for all game constants (Colors, Screen Size, Speeds).
- **`ui.py`**: **Frontend** code. Handles all rendering, menus, and text display.
- **`player.py`**: **Player Logic**. Manages the ambulance movement and health.
- **`vehicles.py`**: **Vehicle Spawning**. Manages traffic cars and their movement.
- **`collision.py`**: **Collision Handling**. Dedicated logic for detecting hits.
- **`score_manager.py`**: **Data Persistence**. Handles scoring and JSON file operations.
- **`level_manager.py`**: **Game Progression**. Manages difficulty levels and traffic scaling.
- **`utils.py`**: Utility functions for loading images and sounds safely.
- **`data/`**: Folder for storing the JSON high score database.
- **`assets/`**: Folder for all media files (Images and Sounds).
