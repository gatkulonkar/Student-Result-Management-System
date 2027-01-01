import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
from database import check_login
#from gui import start_dashboard
import sqlite3

def open_dashboard(role):
    login.destroy()
    import gui
    gui.current_role = role
    print("role sent:", gui.current_role)
    gui.start_dashboard(role)

def check_login(username, password):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT role FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    return user

def open_forgot_password():
    forgot = tk.Toplevel(login)
    forgot.title("Forgot Password")
    forgot.geometry("450x650")
    forgot.configure(bg="#0f172a")
    forgot.resizable(False, False)

    tk.Label(
        forgot,
        text="Forgot Password",
        font=("Segoe UI", 20, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=20)

    tk.Label(
        forgot,
        text="Username",
        font=("Segoe UI", 11, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=(10,5))

    username_fp = tk.Entry(
        forgot,
        font=("Segoe UI",12),
        width=28
    )
    username_fp.pack(pady=5)

    question_label = tk.Label(
        forgot,
        text="",
        font=("Segoe UI", 11, "bold"),
        fg="#60a5fa",
        bg="#0f172a",
        wraplength=380
    )
    question_label.pack(pady=(10, 5))

    answer_label = tk.Label(
        forgot,
        text="Security Answer",
        font=("Segoe UI", 11, "bold"),
        fg="white",
        bg="#0f172a"
    )
    answer_label.pack(pady=(15, 5))

    answer_entry = tk.Entry(
        forgot,
        font=("Segoe UI", 12),
        width=30
    )
    answer_entry.pack(pady=5)

    def check_security_question():
        username = username_fp.get().strip()

        if username == "":
            messagebox.showerror(
                "Error",
                "Enter Username"
            )
            return

        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        print("forgot password database:",
              conn.execute("PRAGMA database_list").fetchone()[2])

        cursor.execute(
            """
            SELECT security_question FROM users WHERE username=?
            """,
            (username,)
        )
        result = cursor.fetchone()
        conn.close()

        if result is None:
            messagebox.showerror("Error", "Username not found")
            return

        question_label.config(
            text="Security Question:\n" + result[0]
        )

        answer_label.pack(pady=(15, 5))
        answer_entry.pack(pady=5)

        answer_entry.focus()

    tk.Button(
        forgot,
        text="Next",
        font=("Segoe UI",12,"bold"),
        bg="#2563eb",
        fg="white",
        command=check_security_question
    ).pack(pady=20)

    verified_username = None
    # Password reset fields (innitially hidden)

    tk.Label(
        forgot,
        text="New Password",
        font=("Segoe UI", 11, "bold"),
        bg="#0f172a",
        fg="white"
    )

    new_password_label = tk.Label(
        forgot,
        text="New Password",
        font=("Segoe UI", 11, "bold"),
        fg="white",
        bg="#0f172a"
    )

    confirm_password_label = tk.Label(
        forgot,
        text="Confirm Password",
        font=("Segoe UI", 11, "bold"),
        fg="white",
        bg="#0f172a"
    )

    new_password_entry = tk.Entry(
        forgot,
        font=("Segoe UI", 12),
        width=30,
        show="*"
    )

    tk.Label(
        forgot,
        text="Confirm Password",
        font=("Segoe UI", 11, "bold"),
        fg="white",
        bg="#0f172a"
    )

    confirm_password_entry = tk.Entry(
        forgot,
        font=("Segoe UI", 12),
        width=30,
        show="*"
    )

    def reset_password():
        if verified_username != username_fp.get().strip():
            messagebox.showerror("Error", "Verify your account first")
            return

        new_password = new_password_entry.get().strip()
        confirm_password = confirm_password_entry.get().strip()

        if not new_password or not confirm_password:
            messagebox.showerror("Error", "Fill both password fields")
            return

        if new_password != confirm_password:
            messagebox.showerror("Error", "Password do not match")
            return

        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE users SET password=? WHERE username=?",
            (new_password, verified_username)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Password reset successfully !"
        )
        forgot.destroy()

    def verify_security_answer():
        nonlocal verified_username

        verified_username = None
        username = username_fp.get().strip()
        answer  = answer_entry.get().strip()

        if not answer:
            messagebox.showerror("Error", "Enter Security Answer")
            return

        conn = sqlite3.connect("student.db")
        cursor = conn.cursor()

        cursor.execute("""SELECT security_answer FROM users WHERE username=?""", (username,))

        result = cursor.fetchone()
        conn.close()

        if result and result[0] and answer.casefold() == result[0].strip().casefold():
            verified_username = username

            messagebox.showinfo(
                "Success", "Security answer verified !"
            )

            #Display password reset fields
            new_password_label.pack(pady=(10, 5))
            new_password_entry.pack(pady=5)
            confirm_password_label.pack(pady=(10, 5))
            confirm_password_entry.pack(pady=5)
            reset_button.pack(pady=15)

        else:
            messagebox.showerror(
                "Error", "Incorrect security answer"
            )
    tk.Button(
        forgot,
        text="Verify",
        font=("Segoe UI", 12, "bold"),
        bg="#16a34a",
        fg="white",
        command=verify_security_answer
    ).pack(pady=10)

    reset_button = tk.Button(
        forgot,
        text="Reset Password",
        font=("Segoe UI", 12, "bold"),
        bg="#2563eb",
        fg="white",
        command=reset_password
    )

def login_system():

    username = username_entry.get().strip()
    password = password_entry.get().strip()

    user = check_login(username,password)

    if user:
        role = user[0]

        import gui
        gui.current_username = username
        gui.current_role = role

        login.destroy()
        gui.start_dashboard(role)

    else:
        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password"
        )

login = tk.Tk()

Window_width = 650
Window_height = 750

screen_width = login.winfo_screenwidth()
screen_height = login.winfo_screenheight()

x = (screen_width // 2) - (Window_width // 2)
y = 20

login.geometry(f"{Window_width}x{Window_height}+{x}+{y}")

login.title("Student Management System")

login.configure(bg="#0f172a")

login.resizable(False, False)

img = Image.open("logo.png")
img = img.resize((120, 120),Image.LANCZOS)

logo = ImageTk.PhotoImage(img)

logo_label = tk.Label(
    login,
    image=logo,
    bg="#0f172a"
)

logo_label.image = logo
logo_label.pack(pady=(25,10))

tk.Label(
    login,
    text="STUDENT\nMANAGEMENT SYSTEM",
    font=("Segoe UI", 28, "bold"),
    fg="white",
    bg="#0f172a"
).pack(pady=(10,5))

tk.Label(
    login,
    text="Welcome Back!\nPlease login to continue",
    font=("Segoe UI", 11),
    fg="#d1d5db",
    bg="#0f172a"
).pack(pady=(0,20))

tk.Label(
    login,
    text="Role",
    font=("Segoe UI", 12, "bold"),
    fg="white",
    bg="#0f172a"
).pack(pady=(10, 5))

role_var = tk.StringVar()

role_combo = ttk.Combobox(
    login,
    textvariable=role_var,
    values=["Admin", "Teacher", "Principal"],
    state="readonly",
    width=25,
    font=("Segoe UI", 13)
)

role_combo.current(0)
role_combo.pack(pady=(0, 10))

tk.Label(
    login,
    text="Username",
    font=("Segoe UI", 13),
    bd=0,
    highlightthickness=2,
    highlightbackground="#2563eb",
    highlightcolor="#3b82f6",
    width=25,
    fg="white",
    bg="#0f172a",
    ).pack(pady=(10, 5))

username_entry = tk.Entry(
    login,
    font=("Segoe UI", 12),
    width=28
)
username_entry.pack(pady=8)

tk.Label(
    login,
    text="Password",
    font=("Segoe UI", 13),
    bd=0,
    highlightthickness=2,
    highlightbackground="#2563eb",
    highlightcolor="#3b82f6",
    width=25,
    fg="white",
    bg="#0f172a"
).pack(pady=(10, 5))

password_entry = tk.Entry(
    login,
    font=("Segoe UI",12),
    width=28,
    show="*"
)
password_entry.pack(pady=8)

login_btn = tk.Button(
    login,
    text="LOGIN",
    font=("Segoe UI",14,"bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    width=22,
    height=2,
    relief="flat",
    command=login_system
)

login_btn.pack(pady=(15,5))

forgot_btn = tk.Button(
    login,
    text="Forgot Password ?",
    font=("Segoe UI", 13, "underline"),
    fg="#60a5fa",
    bg="#0f172a",
    activebackground="#0f172a",
    activeforeground="#93c5fd",
    bd=0,
    relief="flat",
    cursor="hand2",
    command=open_forgot_password
    )
forgot_btn.pack()

print(login.winfo_children())
login.mainloop()