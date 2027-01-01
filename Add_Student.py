import tkinter as tk
from tkinter import messagebox
from database import add_student

def open_add_student(root):
    window = tk.Toplevel(root)
    window.title("SRMS PRO - Add Student")
    window.geometry("700x650")
    window.configure(bg="#0F172A")

    title = tk.Label(
        window,
        text="ADD NEW STUDENT",
        font=("Arial", 20, "bold"),
        bg="#0F172A",
        fg="white"
    )
    title.pack(pady=20)

    # Roll No
    tk.Label(window, text="Roll Number",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    roll_entry = tk.Entry(window,
    width=35)
    roll_entry.pack(pady=5)

    #Student Name
    tk.Label(window, text="Student Name",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    name_entry = tk.Entry(window,
    width=35)
    name_entry.pack(pady=5)

    #Class
    tk.Label(window, text="Class",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    class_entry = tk.Entry(window,
    width=35)
    class_entry.pack(pady=5)

    #Python
    tk.Label(window, text="Python",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    python_entry = tk.Entry(window,
    width=35)
    python_entry.pack(pady=5)

    #java
    tk.Label(window, text="Java",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    java_entry = tk.Entry(window,
    width=35)
    java_entry.pack(pady=5)

    #Data Structure
    tk.Label(window, text="Data Structure",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    ds_entry = tk.Entry(window,
    width=35)
    ds_entry.pack(pady=5)

    #Maths
    tk.Label(window, text="Maths",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    maths_entry = tk.Entry(window,
    width=35)
    maths_entry.pack(pady=5)

    #English
    tk.Label(window, text="English",
    bg="#0F172A", fg="white",
    font=("Arial", 12)).pack()
    english_entry = tk.Entry(window,
    width=35)
    english_entry.pack(pady=5) 

    def save_student():
        roll = int(roll_entry.get())
        name = name_entry.get()
        class_name = class_entry.get()

        python = int(python_entry.get())
        java = int(java_entry.get())
        ds = int(ds_entry.get())
        maths = int(maths_entry.get())
        english = int(english_entry.get())

        add_student(
            roll,
            name,
            class_name,
            python,
            java,
            ds,
            maths,
            english
        )
        try:
            messagebox.showinfo(
                "Success",
                "Student Saved Successfully"
            )
        except Exception as e:
            messagebox.showerror(
            "Error",
            str(e)
        )

        save_btn = tk.Button(
        window,
        text="Save Student",
        command=save_student,
        bg="#2563EB",
        fg="white",
        font=("Arial", 12, "bold"),
        width=20
    )
        save_btn.pack(pady=20)
