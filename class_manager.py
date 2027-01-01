import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from database import add_class

def get_all_classes():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS classes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            class_name TEXT UNIQUE,
            class_teacher TEXT,
            strength INTEGER
        )
    """)

    cursor.execute("SELECT * FROM classes")
    data = cursor.fetchall()

    conn.commit()
    conn.close()
    return data

def delete_class(class_id):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM classes WHERE id=?",
        (class_id,)
    )

    conn.commit()
    conn.close()


def open_class_manager(root):

    window = tk.Toplevel(root)
    window.title("Class Manager")
    window.geometry("950x700")
    window.configure(bg="#0F172A")

    title = tk.Label(
        window,
        text="CLASS MANAGER",
        font=("Arial",22,"bold"),
        bg="#0F172A",
        fg="white"
    )
    title.pack(pady=10)

    form = tk.Frame(window,bg="#0F172A")
    form.pack(pady=10)

    tk.Label(
        form,
        text="Class Name",
        bg="#0F172A",
        fg="white"
    ).grid(row=0,column=0,padx=10,pady=10)

    class_entry = tk.Entry(form,width=30)
    class_entry.grid(row=0,column=1)

    tk.Label(
        form,
        text="Class Teacher",
        bg="#0F172A",
        fg="white"
    ).grid(row=1,column=0,padx=10,pady=10)

    teacher_entry = tk.Entry(form,width=30)
    teacher_entry.grid(row=1,column=1)

    tk.Label(
        form,
        text="Strength",
        bg="#0F172A",
        fg="white"
    ).grid(row=2,column=0,padx=10,pady=10)

    strength_entry = tk.Entry(form,width=30)
    strength_entry.grid(row=2,column=1)
    tree = ttk.Treeview(
        window,
        columns=("ID", "Class", "Teacher", "Strength"),
        show="headings",
        height=10
    )

    tree.heading("ID", text="ID")
    tree.heading("Class", text="Class")
    tree.heading("Teacher", text="Teacher")
    tree.heading("Strength", text="Strength")

    tree.column("ID", width=60)
    tree.column("Class", width=220)
    tree.column("Teacher", width=220)
    tree.column("Strength", width=120)
    btn_frame = tk.Frame(window, bg="#0F172A")
    btn_frame.pack(pady=10)

    def load_classes():
        tree.delete(*tree.get_children())

        for row in get_all_classes():
            tree.insert("", tk.END, values=row)

    def save_class():

        class_name = class_entry.get().strip()
        teacher = teacher_entry.get().strip()
        strength = strength_entry.get().strip()

        if class_name == "" or teacher == "" or strength == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        try:
            add_class(class_name, teacher, int(strength))

            messagebox.showinfo(
                "Success",
                "Class Added Successfully"
            )

            class_entry.delete(0, tk.END)
            teacher_entry.delete(0, tk.END)
            strength_entry.delete(0, tk.END)

            load_classes()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

    def delete_class():
        selected = tree.focus()

        if not selected:
            messagebox.showerror("Error", "Please select a class")
            return

        values = tree.item(selected, "values")
        class_id = values[0]

        from database import delete_class as db_delete_class
        db_delete_class(class_id)

        load_classes()
        messagebox.showinfo("Success", "Class Deleted Successfully")

    tk.Button(
        btn_frame,
        text="Add Class",
        command=save_class,
        bg="#2563EB",
        fg="white",
        width=15
    ).grid(row=0, column=0, padx=10)

    tk.Button(
        btn_frame,
        text="Load Classes",
        command=load_classes,
        bg="#16A34A",
        fg="white",
        width=15
    ).grid(row=0, column=1, padx=10)

    tk.Button(
        btn_frame,
        text="Delete Class",
        command=delete_class,
        bg="#DC2626",
        fg="white",
        width=15
    ).grid(row=0, column=2, padx=10)

    tree.pack(pady=15)
