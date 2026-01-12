import tkinter as tk

# Create main window
root = tk.Tk()
root.title("My Website")
root.geometry("600x400")
root.resizable(False, False)

# ---------- FUNCTIONS ----------
def show_monthsary_page():
    home_frame.pack_forget()
    monthsary_frame.pack(fill="both", expand=True)

def go_home():
    monthsary_frame.pack_forget()
    home_frame.pack(fill="both", expand=True)

# ---------- HOME PAGE ----------
home_frame = tk.Frame(root, bg="#f5f5f5")

title = tk.Label(
    home_frame,
    text="Welcome Bossing",
    font=("Helvetica", 24, "bold"),
    bg="#f5f5f5"
)
title.pack(pady=40)

subtitle = tk.Label(
    home_frame,
    text="Click me ;)",
    font=("Helvetica", 14),
    bg="#f5f5f5"
)
subtitle.pack(pady=10)

button = tk.Button(
    home_frame,
    text="Click NGAAA",
    font=("Helvetica", 14),
    bg="#ff69b4",
    fg="white",
    padx=20,
    pady=10,
    command=show_monthsary_page
)
button.pack(pady=30)

# ---------- MONTHSARY PAGE ----------
monthsary_frame = tk.Frame(root, bg="#fff0f5")

message = tk.Label(
    monthsary_frame,
    text="Happy Monthsary, Love ❤️",
    font=("Helvetica", 28, "bold"),
    bg="#fff0f5",
    fg="#d63384"
)
message.pack(expand=True)

back_button = tk.Button(
    monthsary_frame,
    text="← Back",
    font=("Helvetica", 12),
    command=go_home
)
back_button.pack(pady=20)

# Start on home page
home_frame.pack(fill="both", expand=True)

root.mainloop()