import wave
import math
import struct
import os

sample_rate = 22050  # 22.05 kHz sampling rate is perfect for retro arcade sound

def write_wav(filename, data):
    """Writes list of float samples (-1.0 to 1.0) as 16-bit mono WAV file"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with wave.open(filename, 'wb') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2) # 16-bit
        wav.setframerate(sample_rate)
        
        packed_data = bytearray()
        for sample in data:
            # Clip sample
            sample = max(-1.0, min(1.0, sample))
            # Convert to 16-bit signed integer
            val = int(sample * 32767)
            packed_data.extend(struct.pack('<h', val))
            
        wav.writeframes(packed_data)
    print(f"Created {filename} ({len(data)} samples)")

def generate_pickup():
    # Two notes: B5 (987.77 Hz) for 0.08s, then E6 (1318.51 Hz) for 0.25s
    data = []
    
    # Note 1: B5
    n1_len = int(sample_rate * 0.08)
    for i in range(n1_len):
        t = i / sample_rate
        # Envelope: quick decay
        env = (1.0 - (i / n1_len)) ** 1.5
        # Triangle/square hybrid wave
        val = 0.5 * math.sin(2 * math.pi * 987.77 * t) + 0.3 * (1.0 if math.sin(2 * math.pi * 987.77 * 1.005 * t) > 0 else -1.0)
        data.append(val * env * 0.5)
        
    # Note 2: E6
    n2_len = int(sample_rate * 0.25)
    for i in range(n2_len):
        t = i / sample_rate
        env = (1.0 - (i / n2_len)) ** 1.8
        val = 0.5 * math.sin(2 * math.pi * 1318.51 * t) + 0.3 * (1.0 if math.sin(2 * math.pi * 1318.51 * 1.005 * t) > 0 else -1.0)
        data.append(val * env * 0.5)
        
    return data

def generate_success():
    # Ascending arpeggio: C5 (523.25), E5 (659.25), G5 (783.99), C6 (1046.50), E6 (1318.51)
    notes = [523.25, 659.25, 783.99, 1046.50, 1318.51]
    note_dur = 0.08
    data = []
    
    for idx, freq in enumerate(notes):
        n_len = int(sample_rate * (note_dur if idx < len(notes)-1 else 0.4))
        for i in range(n_len):
            t = i / sample_rate
            env = (1.0 - (i / n_len)) ** 1.5
            
            # Vibrato on final note
            f = freq
            if idx == len(notes) - 1:
                vib = 15 * math.sin(2 * math.pi * 8 * t)
                f += vib
                
            val = 0.6 * math.sin(2 * math.pi * f * t) + 0.25 * math.sin(2 * math.pi * (f/2) * t) # sub-octave
            data.append(val * env * 0.45)
            
    return data

def generate_crash():
    # Bassy explosion: noise mixed with dropping pitch sweep
    duration = 0.6
    n_len = int(sample_rate * duration)
    data = []
    
    import random
    random.seed(42) # repeatable noise
    
    for i in range(n_len):
        t = i / sample_rate
        env = (1.0 - (i / n_len)) ** 2.0
        
        # Noise
        noise = random.uniform(-1.0, 1.0)
        
        # Pitch sweep from 160Hz down to 20Hz
        freq = 160.0 * (1.0 - i/n_len) + 20.0
        sweep = math.sin(2 * math.pi * freq * t)
        
        # Filter simulation (running average for simple lowpass filter)
        val = 0.4 * noise + 0.6 * sweep
        data.append(val * env * 0.7)
        
    return data

def generate_siren():
    # 2.0s loop of wailing siren (sweeps 600Hz to 850Hz and back)
    duration = 2.0
    n_len = int(sample_rate * duration)
    data = []
    
    for i in range(n_len):
        t = i / sample_rate
        # Pitch LFO: smooth sine wave modulation at 1 Hz (one complete cycle in 2 seconds)
        # Sweeping frequency between 600Hz and 850Hz
        freq = 725.0 + 125.0 * math.sin(2 * math.pi * 1.0 * t)
        
        # Triangle wave formula
        val = 2.0 * abs(2.0 * (t * freq - math.floor(t * freq + 0.5))) - 1.0
        
        # Smooth start/end to avoid pops in looping
        fade_env = 1.0
        if i < 500:
            fade_env = i / 500
        elif i > n_len - 500:
            fade_env = (n_len - i) / 500
            
        data.append(val * fade_env * 0.2)
        
    return data

if __name__ == "__main__":
    sounds_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds")
    
    write_wav(os.path.join(sounds_dir, "pickup.wav"), generate_pickup())
    write_wav(os.path.join(sounds_dir, "success.wav"), generate_success())
    write_wav(os.path.join(sounds_dir, "crash.wav"), generate_crash())
    write_wav(os.path.join(sounds_dir, "siren.wav"), generate_siren())
    print("All synthesized retro WAV files generated successfully!")
