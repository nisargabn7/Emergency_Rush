import shutil
import os

# Source folder (where the images were generated)
src_folder = r"C:\Users\Niveditha B N\.gemini\antigravity\brain\2f291619-966f-48c1-a641-7d86aec49495"

# Destination folder (where the game expects them)
dst_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "images")

# mapping of generated names to game names
assets = {
    "ambulance_sprite_1778678340899.png": "ambulance.png",
    "traffic_car_sprite_1778678355722.png": "car.png",
    "red_car_sprite_1778681807364.png": "car_red.png",
    "blue_car_sprite_1778681822910.png": "car_blue.png",
    "delivery_truck_sprite_1778681837219.png": "truck.png",
    "hospital_icon_1778678370264.png": "hospital.png",
    "patient_icon_1778678383541.png": "patient.png",
    "road_texture_1778678401701.png": "road.png"
}

print(f"Checking assets in {src_folder}...")

os.makedirs(dst_folder, exist_ok=True)

for src_name, dst_name in assets.items():
    src_path = os.path.join(src_folder, src_name)
    dst_path = os.path.join(dst_folder, dst_name)
    
    if os.path.exists(src_path):
        try:
            shutil.copy(src_path, dst_path)
            print(f"[SUCCESS] Copied {src_name} to {dst_name}")
        except Exception as e:
            print(f"[ERROR] Could not copy {src_name}: {e}")
    else:
        print(f"[MISSING] Could not find {src_name} at source.")

print("\nAsset fixing complete! Now try running: python main.py")
