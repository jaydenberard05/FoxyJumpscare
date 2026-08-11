import tkinter as tk 
from PIL import Image, ImageTk 
import pygame 
import random 
import os 
import keyboard # Allows monitoring the Escape key globally in the background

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
    os._exit(0) # Forces the entire background Python process to exit immediately

def trigger_jumpscare():
    global current_root
    
    # Use tk.Toplevel() instead of tk.Tk() so it links properly to timer_root
    root = tk.Toplevel(timer_root)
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
    frame_durations = []  # Store individual frame durations from the GIF
    
    try:
        while True:
            frame_rgba = gif.copy().convert("RGBA")
            resized_frame = frame_rgba.resize((width, height), Image.Resampling.LANCZOS)
            frames.append(ImageTk.PhotoImage(resized_frame))
            
            # Fallback to 100ms if a frame duration is not found or is 0
            dur = gif.info.get('duration', 100)
            frame_durations.append(dur if dur > 0 else 100)
            
            gif.seek(len(frames))
    except EOFError:
        pass
        
    label = tk.Label(root, image=frames[0], bg=TRANS_COLOR)
    label.pack(fill=tk.BOTH, expand=True)
    label.img_references = frames
    
    def update_frame(frame_index):
        if not root.winfo_exists(): # Safety check if window was closed
            return
        frame = frames[frame_index]
        label.config(image=frame)
        next_index = (frame_index + 1) % len(frames)
        
        # Use the specific duration for the current frame
        duration = frame_durations[frame_index]
        root.after(duration, update_frame, next_index)
        
    def auto_close():
        global current_root
        sound.stop()
        try:
            root.destroy()
        except Exception:
            pass
        current_root = None
        
    sound.play(loops=0)
    root.after(0, update_frame, 0)
    
    # DYNAMIC MATCHING: Calculate the MP3 length in milliseconds
    audio_duration_ms = int(sound.get_length() * 1000)
    
    # Automatically close the jumpscare window precisely when the audio ends
    root.after(audio_duration_ms, auto_close)

def check_timer():
    # 1 in 10000 chance to trigger the jumpscare for testing
    if random.randint(1, 10000) == 1:
        trigger_jumpscare()
    # Check again every 5 seconds (5000 milliseconds)
    timer_root.after(900000, check_timer)

# Set up the global background hotkey listener
keyboard.add_hotkey('escape', hard_exit)

# Main background loop manager
timer_root = tk.Tk()
timer_root.withdraw()
timer_root.after(900000, check_timer)
timer_root.mainloop()