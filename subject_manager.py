import tkinter as tk
from tkinter import ttk, messagebox
from database import add_subject,get_subjects, delete_subject
def open_subject_manager(root):

    window = tk.Toplevel(root)
    window.title("SRMS PRO - subject Manager")
    window.geometry("600x500")
    window.configure(bg="#0f172a")

    tk.Label(
        window,
        text="SUBJECT MANAGEMENT",
        font=("Arial",20,"bold"),
        bg="#0f172a",
        fg="white"
    ).pack(pady=20)

    tk.Label(window,text="Class",bg="#0f172a",
            fg="white").pack()
    
    class_entry = tk.Entry(window,width=30)
    class_entry.pack(pady=5)

    tk.Label(window,text="Subject",bg="#0f172a",
            fg="white").pack()
    
    subject_entry = tk.Entry(window,width=30)
    subject_entry.pack(pady=5)

    listbox = tk.Listbox(window,width=40,height=10)
    listbox.pack(pady=15)

    def refresh():
        listbox.delete(0,tk.END)
        data = get_subjects(class_entry.get())

        for s in data:
            listbox.insert(tk.END,s)

    def save():
        if class_entry.get()=="" or subject_entry.get()=="":
            messagebox.showerror("Error","Fail all fields")
            return
        add_subject(
            class_entry.get(),
            subject_entry.get()
        )
        messagebox.showinfo("Success","Subject Added Successfully")

        subject_entry.delete(0,tk.END)
        refresh()

    def remove():
        if not listbox.curselection():
            return
        
        subject = listbox.get(listbox.curselection())

        delete_subject(
            class_entry.get(),
            subject
        )

        refresh()

    tk.Button(
        window,
        text="Add Subject",
        command=save,
        bg="green",
        fg="white"
    ).pack(pady=5)

    tk.Button(
        window,
        text="Load Subjects",
        command=refresh,
        bg="#2563eb",
        fg="white"
    ).pack(pady=5)
    
    tk.Button(
    window,
        text="Delete Selected Subject",
        command=remove,
        bg="red",
        fg="white"
    ).pack(pady=5)
