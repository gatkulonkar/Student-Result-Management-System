import subprocess
import sys
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import ttk

splash = tk.Tk()

logo = Image.open("Assets/logo.png")
logo = logo.resize((100, 100))
logo_img = ImageTk.PhotoImage(logo)

splash.title("Student Management System")

splash.geometry("650x400")

splash.configure(bg="#0f172a")

splash.overrideredirect(True)

window_width = 650
window_height = 500

screen_width = splash.winfo_screenwidth()
screen_height = splash.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

splash.geometry(f"{window_width}x{window_height}+{x}+{y}")

logo_label = tk.Label(
    splash,
    image=logo_img,
    bg="#0f172a"
)
logo_label.image = logo_img
logo_label.pack(pady=(20, 8))

title = tk.Label(
    splash,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Segoe UI", 24, "bold"),
    fg="white",
    bg="#0f172a"
)
title.pack(pady=(5, 3))

subtitle = tk.Label(
    splash,
    text="PRO VERSION",
    font=("Segoe UI", 14, "bold"),
    fg="#60a5fa",
    bg="#0f172a"
)
subtitle.pack(pady=(0, 8))

college = tk.Label(
    splash,
    text="Annasaheb Magar Mahavidyalaya\nSavitribai Phule Pune University",
    font=("Segoe UI", 11),
    fg="white",
    bg="#0f172a",
    justify="center"
)
college.pack(pady=(0, 15))

progress = ttk.Progressbar(
    splash,
    orient="horizontal",
    length=350,
    mode="determinate"
)
progress.pack(pady=25)

percent_label = tk.Label(
    splash,
    text="0%",
    font=("Segoe UI", 10, "bold"),
    fg="white",
    bg="#0f172a"
)
percent_label.pack()

loading_label = tk.Label(
    splash,
    text="Initializing...",
    font=("Segoe UI", 10),
    fg="#60a5fa",
    bg="#0f172a"
)
loading_label.pack(pady=5)

progress_value = 0

messages = [
    "Initializing System...",
    "Loading Modules...",
    "Connecting Database...",
    "Preparing Dashboard...",
    "Launching Login..."
]

def loading():

    global progress_value

    if progress_value <= 100:

        progress["value"] = progress_value
        percent_label.config(text=f"{progress_value}%")

        if progress_value < 20:
            loading_label.config(text=messages[0]
            )
        elif progress_value < 40:
            loading_label.config(text=messages[1]
            )
        elif progress_value < 70:
            loading_label.config(text=messages[2]
            )
        elif progress_value < 90:
            loading_label.config(text=messages[3]
            )
        else:
            loading_label.config(text=messages[4]
            )

        progress_value += 1

        splash.after(60, loading)

    else:
        open_login()


def open_login():
    splash.destroy()

    subprocess.Popen([sys.executable,"login.py"])

loading()
splash.mainloop()