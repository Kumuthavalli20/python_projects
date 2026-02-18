import tkinter as tk
from time import strftime
from datetime import datetime

# Theme colors
LIGHT_BG = "#f0f8ff"
DARK_BG = "#0d1117"
LIGHT_TEXT = "#000000"
DARK_TEXT = "#39ff14"

# Track current theme
is_dark_mode = True

# Toggle between light and dark mode
def toggle_theme():
    global is_dark_mode
    is_dark_mode = not is_dark_mode
    update_theme()

def update_theme():
    bg_color = DARK_BG if is_dark_mode else LIGHT_BG
    text_color = DARK_TEXT if is_dark_mode else LIGHT_TEXT
    root.configure(bg=bg_color)
    clock_label.config(bg=bg_color, fg=text_color)
    date_label.config(bg=bg_color, fg=text_color)
    mode_button.config(bg=bg_color, fg=text_color, activebackground="#333333", activeforeground=text_color)

# Function to update time and date
def update_clock():
    time_now = strftime('%H:%M:%S %p')
    date_now = datetime.now().strftime('%A, %d %B %Y')
    clock_label.config(text=time_now)
    date_label.config(text=date_now)
    
    # Animate second blinking effect
    if is_dark_mode:
        sec = int(strftime('%S'))
        if sec % 2 == 0:
            clock_label.config(fg="#00ffff")
        else:
            clock_label.config(fg=DARK_TEXT)
    
    clock_label.after(1000, update_clock)

# Window setup
root = tk.Tk()
root.title("Creative Digital Clock")
root.geometry("600x300")
root.resizable(False, False)
root.configure(bg=DARK_BG)

# Clock display
clock_label = tk.Label(root, font=("Orbitron", 55, "bold"), fg=DARK_TEXT, bg=DARK_BG)
clock_label.pack(pady=(40, 10))

# Date display
date_label = tk.Label(root, font=("Arial", 16), fg=DARK_TEXT, bg=DARK_BG)
date_label.pack()

# Theme toggle button
mode_button = tk.Button(root, text="🌙 Toggle Theme", command=toggle_theme, font=("Arial", 12, "bold"),
                        bg=DARK_BG, fg=DARK_TEXT, relief="groove", bd=2, padx=10, pady=5)
mode_button.pack(pady=20)

# Start
update_theme()
update_clock()
root.mainloop()
