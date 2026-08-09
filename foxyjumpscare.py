import tkinter as tk
from PIL import Image, ImageTk
import pygame
import random
import os
import keyboard  # Allows monitoring the Escape key globally in the background

# Get the local directory of this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sound_path = os.path.join(BASE_DIR, "five-nights-at-freddys-2-full-scream-sound.mp3")
gif_path = os.path.join(BASE_DIR, "fnaf-foxy-jumpscare1.gif")

# Initialize Pygame Mixer and load audio
pygame.mixer.init()
sound = pygame.mixer.Sound(sound_path)

# Track if a jumpscare window is currently active
current_root = None

def hard_exit():
    """Completely shuts down the script, audio, and all windows instantly."""
    global current_root
    sound.stop()
    if current_root:
        try:
            current_root.destroy()
        except Exception:
            pass
    timer_root.destroy()
    os._exit(0)  # Forces the entire background Python process to exit immediately

def trigger_jumpscare():
    global current_root
    
    root = tk.Tk()
    current_root = root
    root.overrideredirect(True)

    width = root.winfo_screenwidth()
    height = root.winfo_screenheight() + 100
    root.geometry(f"{width}x{height}+0+0")

    TRANS_COLOR = "#abcdef" 
    root.config(bg=TRANS_COLOR)
    root.wm_attributes("-transparentcolor", TRANS_COLOR)
    root.attributes("-topmost", True)

    gif = Image.open(gif_path)

    frames = []
    try:
        while True:
            frame_rgba = gif.copy().convert("RGBA")
            resized_frame = frame_rgba.resize((width, height), Image.Resampling.LANCZOS)
            frames.append(ImageTk.PhotoImage(resized_frame))
            gif.seek(len(frames))
    except EOFError:
        pass

    label = tk.Label(root, image=frames, bg=TRANS_COLOR)
    label.pack(fill=tk.BOTH, expand=True)
    label.img_references = frames 

    def update_frame(frame_index):
        frame = frames[frame_index]
        label.config(image=frame)
        next_index = (frame_index + 1) % len(frames)
        duration = gif.info.get('duration', 100)
        root.after(duration, update_frame, next_index)

    def auto_close():
        global current_root
        sound.stop()      
        root.destroy()    
        current_root = None

    sound.play(loops=0) 
    root.after(0, update_frame, 0)

    # Automatically close just the jumpscare window after 3 seconds
    root.after(3000, auto_close)
    
    root.mainloop()

def check_timer():
    # 1 in 10,000 chance to trigger the jumpscare
    if random.randint(1, 10000) == 1:
        trigger_jumpscare()
    
    # Check again every 15 minutes (900,000 milliseconds)
    timer_root.after(900000, check_timer)

# Set up the global background hotkey listener
# Pressing 'Escape' anywhere on the PC at any time will instantly kill the script
keyboard.add_hotkey('escape', hard_exit)

# Main background loop manager
timer_root = tk.Tk()
timer_root.withdraw() 

timer_root.after(900000, check_timer)
timer_root.mainloop()