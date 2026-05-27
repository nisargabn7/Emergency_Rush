# pyrefly: ignore [missing-import]
import pygame

def check_collisions(player, traffic_group, patient_group, hospital_group, powerup_group):
    """
    Checks for all types of collisions in the game.
    """
    # 1. Player vs Traffic (Only if shield is not active)
    hit_vehicles = pygame.sprite.spritecollide(player, traffic_group, not player.shield_active)
    if hit_vehicles and not player.shield_active:
        return "CRASH", hit_vehicles[0]
    
    # 2. Player vs Patient
    if not player.has_patient:
        hit_patients = pygame.sprite.spritecollide(player, patient_group, True)
        if hit_patients:
            return "PICKUP", hit_patients[0]
            
    # 3. Player vs Hospital
    if player.has_patient:
        hit_hospitals = pygame.sprite.spritecollide(player, hospital_group, False)
        if hit_hospitals:
            return "DELIVERY", hit_hospitals[0]

    # 4. Player vs Powerups
    hit_powers = pygame.sprite.spritecollide(player, powerup_group, True)
    if hit_powers:
        return "POWERUP", hit_powers[0]
        
    return None, None
