from tkinter import ttk
from tkinter import messagebox
from database import add_student,get_all_students,delete_student,update_student
from database import get_student_result,create_class_table,create_table,create_subject_table
from subject_manager import open_subject_manager
from class_manager import open_class_manager
from database import update_marks 
from database import update_classes_table
from database import get_student_count
from database import update_security_details
from print_result import create_marksheet 
from tkinter import filedialog,messagebox
from PIL import Image, ImageTk
from datetime import datetime
import os
update_classes_table() 
import tkinter as tk
import sqlite3
import shutil

current_role = None
current_username = ""

def start_dashboard(role):
    global current_role
    current_role = role
    create_gui()
    print("role received:", current_role)

    import sqlite3

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    print(cursor.fetchall())

    conn.close()

# main window
def total_students():
    conn =sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    conn.close()
    return count 

def passed_students():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students WHERE grade != 'Fail'")
    count = cursor.fetchone()[0]

    conn.close()
    return count

def Failed_students():
    conn =sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students WHERE grade ='Fail'")
    count = cursor.fetchone()[0]

    conn.close()
    return count

def pass_percentage():
    total = total_students()

    if total == 0:
        return 0

    return round((passed_students() / total) * 100, 1)

def load_students():
    student_table.delete(*student_table.get_children())
    conn = sqlite3.connect("student.db")
    cursor =conn.cursor()

    cursor.execute("""
        SELECT roll, name, class_name, total, percentage, grade FROM students """)
    rows = cursor.fetchall()
    print(rows)
    conn.close()

    for row in rows:
        student_table.insert("",
        "end", values=row)
    create_table()
    create_subject_table()
    create_class_table()

def save_student():
    global photo_path
    print("save button clicked")
    roll = entries["Roll No"].get()
    name = entries["Name"].get()
    
    student_class = entries["Class"].get()
    python_marks = entries["Python"].get()
    java_marks = entries["Java"].get()
    ds_marks = entries["DS"].get()
    maths_marks =entries["Maths"].get()
    english_marks =entries["English"].get()

    print("Roll:", roll)
    print("Name:", name)
    print("Class:", student_class)
    print("Python:", python_marks)
    print("Java:", java_marks)
    print("DS:", ds_marks)
    print("Maths:", maths_marks)
    print("English:", english_marks)

    add_student(
         int(roll),
         name,
         student_class,
         int(python_marks),
         int(java_marks),
         int(ds_marks),
         int(maths_marks),
         int(english_marks),
         photo_path if photo_path else ""
    )

    messagebox.showinfo(
         "success",
         "student saved successfully"
    )
    photo_path = ""

def open_add_student():
    add_window = tk.Toplevel(root)
    add_window.title("Add Student")
    add_window.geometry("500x600")
    add_window.configure(bg="#0F172A")
    
    tk.Label(
        add_window,
        text="Add New Student",
        font=("Arial",18,"bold"),
        bg="#0F172A",
        fg="white"
    ).pack(pady=15)

    form_frame = tk.Frame(add_window,bg="#0f172a")
    form_frame.pack(fill="both", expand=True, padx=20, pady=10)

    global photo_path
    photo_path = ""

    fields = [
        "Roll No",
        "Name",
        "Class",
        "Python",
        "Java",
        "DS",
        "Maths",
        "English"
    ]
    global entries
    entries = {}

    for i, field in enumerate(fields):
        tk.Label(
            form_frame,
            text=field,
            bg="#0f172a",
            fg="white",
            font=("Arial",11,"bold")
        ).grid(row=i, column=0, padx=10, pady=8, sticky="w")

        entry = tk.Entry(form_frame, width=35, font=("Arial", 12))

        entry.grid(row=i, column=1, padx=10, pady=8)

        entries[field] = entry

    photo_canvas = tk.Canvas(
        form_frame,
        bg="white",
        width=180,
        height=180,
        highlightthickness=1,
        highlightbackground="grey"
    )
    photo_canvas.grid(row=8,column=1,pady=10)

    def choose_photo():
        global photo_path

        file = filedialog.askopenfilename(
            title="Select Student Photo",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if file:
            photo_path = file
            image = Image.open(file)
            image = image.resize((180, 180),
            Image.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            photo_canvas.delete("all")
            photo_canvas.create_image(90, 90, image=photo)
            photo_canvas.image = photo

    upload_btn = tk.Button(
        form_frame,
        text="Choose_photo",
        command=choose_photo,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI", 11,"bold")
    )
    upload_btn.grid(row=11,column=1,pady=5)

    tk.Button(add_window,
    text="Save Student",
    command=save_student,
    bg="#2563EB",
    fg="white",
    font=("Segoe UI", 12, "bold")
    ).pack(pady=20)

    photo_path = ""
    photo_preview = None

def open_view_students():
    view_window = tk.Toplevel(root)
    view_window.title("View Students")
    view_window.geometry("1550x850")
    view_window.state("zoomed")
    view_window.configure(bg="white")

    left_frame = tk.Frame(view_window, bg="white")
    left_frame.pack(side="left", fill="both", expand=True)

    right_frame = tk.Frame(view_window, bg="#f5f7fa", width=280)
    right_frame.pack(side="right", fill="y")
    right_frame.pack_propagate(False)

    photo_label = tk.Label(
        right_frame,
        bg="white",
        relief="solid",
        bd=2,
        font=("Segoe UI", 10)
    )
    photo_label.pack(pady=20)

    info_frame = tk.LabelFrame(
    right_frame,
    text="Student Details",
    font=("Segoe UI", 11, "bold"),
    bg="#f5f7fa",
    fg="#1e293b",
    padx=10,
    pady=10
    )
    info_frame.pack(pady=15, anchor="w", padx=15)

    labels = ["Name", "Class", "Roll No", "Percentage", "Grade"]
    value_labels = {}

    for i, text in enumerate(labels):
        tk.Label(
            info_frame,
            text=text,
            font=("Segoe UI", 11, "bold"),
            bg="#f5f7fa",
            fg="#111827"
        ).grid(row=i, column=0, sticky="w", pady=5)

        tk.Label(
            info_frame,
            text=":",
            font=("Segoe UI", 11, "bold"),
            bg="#f5f7fa",
            fg="#111827"
        ).grid(row=i, column=1, padx=5)

        value = tk.Label(
            info_frame,
            text="",
            font=("Segoe UI", 11),
            bg="#f5f7fa",
            fg="#111728",
            width=20,
            anchor="w",
            wraplength=160,
            justify="left"
        )
        value.grid(row=i, column=2, sticky="w")
        value_labels[text] = value
        
    def show_photo(event):
        selected = tree.focus()

        photo_label.config(image="")
        photo_label.image = None
        photo_label.config(text="No Photo")

        if not selected:
            return
        data = tree.item(selected)["values"]
        roll = data[0]

        students = get_all_students()

        for student in students:
            if str(student[0]) == str(roll):
                photo_path = student[11]
                print("Roll:", student[0])
                print("photo:", repr(photo_label))
# photo column 
                break
        else:
            return
        from PIL import Image, ImageTk, ImageOps

        value_labels["Name"].config(text=student[1])
        value_labels["Class"].config(text=student[2])
        value_labels["Roll No"].config(text=student[0])
        value_labels["Percentage"].config(text=f"{student[9]}%")
        value_labels["Grade"].config(text=student[10])

        if photo_path and os.path.exists(photo_path):
            image = Image.open(photo_path)
            image.thumbnail((200, 200), Image.LANCZOS)

            photo = ImageTk.PhotoImage(image)

            photo_label.config(image=photo, text="")
            photo_label.image = photo
            
        else:
            photo_label.config(image="")
            photo_label.image = None
            photo_label.config(text="No Photo")

    columns = (
        "Roll No",
        "Name",
        "Class",
        "Python",
        "Java",
        "DS",
        "Maths",
        "English",
        "Total",
        "Percentage",
        "Grade"
    )

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        background="white",
        foreground="black",
        rowheight=30,
        fieldbackground="white",
        font=("Segoe UI", 10)
    )

    style.configure(
        "Treeview.Heading",
        background="#2563eb",
        foreground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat"
    )

    style.map(
        "Treeview",
        background=[("selected","#3b82f6")],
        foreground=[("selected","white")]
    )
    
    tree = ttk.Treeview(
        left_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    students = get_all_students()

    for i, student in enumerate(students):

        if i % 2 == 0:
            tree.insert(
                "",
                tk.END,
                values=student,
                tags=("even",)
            )
        else:
            tree.insert(
                "",
                tk.END,
                values=student,
                tags=("odd",)
            )
    tree.tag_configure(
        "even",
        background="#f8fafc"
    )

    tree.tag_configure(
        "odd",
        background="white"
    )

    scrollbar = ttk.Scrollbar(
        left_frame,
        orient="vertical",
        command=tree.yview
    )

    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    tree.bind("<<TreeviewSelect>>", show_photo)

def open_delete_student():
    delete_window = tk.Toplevel(root)
    delete_window.title("Delete Student")
    delete_window.geometry("400x250")
    delete_window.configure(bg="#0F172A")

    tk.Label(
        delete_window,
        text="Delete Student",
        font=("Arial", 18, "bold"),
        bg="#0F172A",
        fg="white"
    ).pack(pady=15)
    
    tk.Label(
        delete_window,
        text="Enter Roll Number",
        bg="#0F172A",
        fg="white",
    ).pack()

    roll_entry = tk.Entry(delete_window, width=30)
    roll_entry.pack(pady=10)

    def delete_now():
        roll = roll_entry.get()
        if roll == "":
            messagebox.showerror("Error", "Enter Roll Number")
            return
        
        delete_student(int(roll))

        messagebox.showinfo("Success",
        "Student Deleted Successfully")
        delete_window.destroy()

    tk.Button(
        delete_window,
        text="Delete",
        command=delete_now,
        bg="red",
        fg="white",
        font=("Segoe UI", 12, "bold")
    ).pack(pady=20)

def backup_database():

    backup_file = filedialog.asksaveasfilename(

        title="Save Backup",

        defaultextension=".db",

        filetypes=[("Database Files", "*.db")]
    )

    if backup_file:

        shutil.copy("student.db", backup_file)

        messagebox.showinfo("Success",
                            "Database Backup Created Successfully!"
        )

def restore_database():
    source = filedialog.askopenfilename(
        filetypes=[("Database Files", "*.db")]
    )

    if source:
        shutil.copy(source, "student.db")
        messagebox.showinfo(
            "Restore Successful",
            "Database restored successfully.\nPlease restart the application."
        )

def open_update_student():

    update_window = tk.Toplevel(root)
    update_window.title("Update Student")
    update_window.geometry("500x600")
    update_window.configure(bg="#0F172A")
    fields = [
        "Roll No",
        "Name",
        "Class",
        "Python",
        "Java",
        "DS",
        "Maths",
        "English"
    ]
    
    entries = {}

    for field in fields:
        tk.Label(
            update_window,
            text=field,
            bg="#0F172A",
            fg="white",
            font=("Arial", 11)
        ).pack()

        entry = tk.Entry(update_window, width=30)
        entry.pack(pady=5)

        entries[field] = entry
    
    def update_now():
        update_student(
            int(entries["Roll No"].get()),
            entries["Name"].get(),
            entries["Class"].get(),
            int(entries["Python"].get()),
            int(entries["Java"].get()),
            int(entries["DS"].get()),
            int(entries["Maths"].get()),
            int(entries["English"].get())
        )

        messagebox.showinfo(
            "Success",
            "Student Updated Successfully"
        )
        student_table.delete(*student_table.get_children())
        load_students()

        update_window.destroy()
    tk.Button(
        update_window,
        text="Update Student",
        command=update_now,
        bg="green",
        fg="white",
        font=("Segoe UI",12,"bold")
    ).pack(pady=20)

def open_search_student():
    search_window = tk.Toplevel(root)
    search_window.title("Search Student")
    search_window.geometry("450x300")
    search_window.configure(bg="#0F172A")

    tk.Label(
        search_window,
        text="Search Student",
        font=("Arial", 18, "bold"),
        bg="#0F172A",
        fg="white"
    ).pack(pady=20)

    tk.Label(
        search_window,
        text="Enter Roll Number",
        font=("Arial", 12),
        bg="#0F172A",
        fg="white"
    ).pack()

    roll_entry = tk.Entry(search_window, width=30)
    roll_entry.pack(pady=10)

    result_label = tk.Label(
        search_window,
        text="",
        bg="#0F172A",
        fg="yellow",
        font=("Arial", 11)
    )
    result_label.pack(pady=15)

    def search_student():
        roll = roll_entry.get()

        if roll == "":
            messagebox.showerror("Error", "Please enter Roll Number")
            return

        students = get_all_students()

        found = False

        for student in students:
            if str(student[0]) == roll:
                result_label.config(
                    text=f"Name : {student[1]}\n"
                         f"Class : {student[2]}\n"
                         f"Total : {student[8]}\n"
                         f"Percentage : {student[9]}%\n"
                         f"Grade : {student[10]}"
                )
                found = True
                break

        if not found:
            result_label.config(text="Student Not Found")

    tk.Button(
        search_window,
        text="Search",
        command=search_student,
        bg="#2563EB",
        fg="white",
        font=("Segoe UI", 12, "bold")
    ).pack(pady=10)

def open_add_marks():

    marks_window = tk.Toplevel(root)
    marks_window.title("Add / Edit Marks")
    marks_window.geometry("500x600")
    marks_window.configure(bg="#0F172A")

    tk.Label(
        marks_window,
        text="ADD / EDIT MARKS",
        font=("Arial",18,"bold"),
        bg="#0F172A",
        fg="white"
    ).pack(pady=15)

    fields = [
        "Roll No",
        "Python",
        "Java",
        "DS",
        "Maths",
        "English"
    ]

    entries = {}

    for field in fields:

        tk.Label(
            marks_window,
            text=field,
            bg="#0F172A",
            fg="white"
        ).pack()

        entry = tk.Entry(marks_window,width=30)
        entry.pack(pady=5)

        entries[field]=entry

    def save_marks():
        update_marks(
        int(entries["Roll No"].get()),
        int(entries["Python"].get()),
        int(entries["Java"].get()),
        int(entries["DS"].get()),
        int(entries["Maths"].get()),
        int(entries["English"].get())
    )

        messagebox.showinfo(
        "Success",
        "Marks Updated Successfully"
    )

        marks_window.destroy()

    tk.Button(
        marks_window,
        text="Save Marks",
        command=save_marks,
        bg="green",
        fg="white",
        font=("Segoe UI",12,"bold")
    ).pack(pady=20)

def open_change_password():
    import tkinter as tk
    from tkinter import messagebox
    from database import change_password

    win = tk.Toplevel(root)
    win.title("Change Password")
    win.geometry("400x300")

    tk.Label(win, text="Old Password").pack(pady=5)
    old_entry = tk.Entry(win,show="*")
    old_entry.pack()

    tk.Label(win, text="New Password").pack(pady=5)
    new_entry = tk.Entry(win,show="*")
    new_entry.pack()

    tk.Label(win, text="Confirm Password").pack(pady=5)
    confirm_entry = tk.Entry(win, show="*")
    confirm_entry.pack()

    def save():
        if new_entry.get() != confirm_entry.get():
            messagebox.showerror("Error", "Password do not match")
            return
        
        print("Current Username:",
        current_username)
        print("Old Password:",
        old_entry.get())

        if change_password(
                current_username,
                old_entry.get(),
                new_entry.get()
        ):
            messagebox.showinfo("Success", "Password Changed Successful")
            win.destroy()
        else:
            messagebox.showerror("Error", "Old Password Incorrect")

    tk.Button(win,text="Change Password",command=save).pack(pady=20)
        
def open_show_result():

    result_window = tk.Toplevel(root)
    result_window.title("Student Result")
    result_window.geometry("700x650")
    result_window.configure(bg="#0F172A")

    tk.Label(
        result_window,
        text="STUDENT RESULT",
        font=("Arial",22,"bold"),
        bg="#0F172A",
        fg="white"
    ).pack(pady=15)

    input_frame = tk.Frame(result_window,bg="#0F172A")
    input_frame.pack(pady=10)

    tk.Label(
        input_frame,
        text="Enter Roll No :",
        bg="#0F172A",
        fg="white",
        font=("Arial",12,"bold")
    ).grid(row=0,column=0,padx=10)

    roll_entry = tk.Entry(input_frame,font=("Arial",12),width=15)
    roll_entry.grid(row=0,column=1,padx=10)

    card = tk.Frame(
        result_window,
        bg="white",
        bd=3,
        relief="ridge"
    )

    card.pack(fill="both",expand=True,padx=20,pady=20)

    def show_result():

        student = get_student_result(int(roll_entry.get()))

        if student:

            for widget in card.winfo_children():
                widget.destroy()

            tk.Label(
                card,
                text="STUDENT MARKSHEET",
                font=("Arial",18,"bold"),
                bg="white",
                fg="#2563EB"
            ).pack(pady=10)

            tk.Label(card,text=f"Roll No : {student[0]}",font=("Arial",12),bg="white").pack(anchor="w",padx=20)
            tk.Label(card,text=f"Name : {student[1]}",font=("Arial",12),bg="white").pack(anchor="w",padx=20)
            tk.Label(card,text=f"Class : {student[2]}",font=("Arial",12),bg="white").pack(anchor="w",padx=20)

            tk.Label(card,text="----------------------------------------------",bg="white").pack()

            table = ttk.Treeview(
                card,
                columns=("Subject","Marks"),
                show="headings",
                height=5
            )

            table.heading("Subject",text="Subject")
            table.heading("Marks",text="Marks")

            table.column("Subject",anchor="center",width=250)
            table.column("Marks",anchor="center",width=120)

            table.insert("",tk.END,values=("Python",student[3]))
            table.insert("",tk.END,values=("Java",student[4]))
            table.insert("",tk.END,values=("DS",student[5]))
            table.insert("",tk.END,values=("Maths",student[6]))
            table.insert("",tk.END,values=("English",student[7]))

            table.pack(pady=10)

            tk.Label(
                card,
                text=f"Total : {student[8]}",
                font=("Arial",13,"bold"),
                bg="white"
            ).pack(anchor="w",padx=20)

            tk.Label(
                card,
                text=f"Percentage : {student[9]:.2f} %",
                font=("Arial",13,"bold"),
                bg="white"
            ).pack(anchor="w",padx=20)

            grade_color="green"

            if student[10]=="Fail":
                grade_color="red"
            elif student[10]=="C":
                grade_color="orange"
            elif student[10]=="B":
                grade_color="blue"

            tk.Label(
                card,
                text=f"Grade : {student[10]}",
                font=("Arial",16,"bold"),
                bg="white",
                fg=grade_color
            ).pack(pady=15)

            result = "PASS"
            result_color = "green"

            if student[10] == "Fail":
                result = "FAIL"
                result_color = "red"

            tk.Label(
                card,
                text=f"Result : {result}",
                font=("Arial",16,"bold"),
                bg="white",
                fg=result_color
            ).pack()

            tk.Label(
                card,
            text="--------------------------------------------",
                bg="white"
            ).pack(pady=10)

            button_frame = tk.Frame(card, bg="white")
            button_frame.pack(pady=10)

            tk.Button(
                button_frame,
                text="🖨 Print",
                command=lambda:
                create_marksheet(student),
                font=("Segoe UI",11,"bold"),
                bg="#2563EB",
                fg="white",
                width=12
            ).grid(row=0,column=0,padx=10)

            tk.Button(
                button_frame,
                text="📄 Save PDF",
                command=lambda:
                create_marksheet(student),
                font=("Segoe UI",11,"bold"),
                bg="#16A34A",
                fg="white",
                width=12
            ).grid(row=0,column=1,padx=10)

            tk.Button(
                button_frame,
                text="❌ Close",
                command=result_window.destroy,
                font=("Segoe UI",11,"bold"),
                bg="#DC2626",
                fg="white",
                width=12
            ).grid(row=0,column=2,padx=10)

        else:
            messagebox.showerror("Error","Student Not Found")

    tk.Button(
        input_frame,
        text="Show Result",
        command=show_result,
        bg="#2563EB",
        fg="white",
        font=("Segoe UI",12,"bold"),
        width=15
    ).grid(row=0,column=2,padx=10)

def create_card(parent, title, value, bg):
    import tkinter as tk

    frame = tk.Frame(
        parent,
        bg=bg,
        width=220,
        height=110,
        bd=0,
        relief="flat"
    )

    frame.pack_propagate(False)

    tk.Label(
        frame,
        text=title,
        bg=bg,
        fg="white",
        font=("Segoe UI", 12, "bold")
    ).pack(pady=(15,5))

    value_label = tk.Label(
        frame,
        text=str(value),
        bg=bg,
        fg="white",
        font=("Segoe UI", 22, "bold")
    )

    value_label.pack()
    return frame, value_label

def open_about_project():
    about = tk.Toplevel(root)
    about.title("About Project")
    about.geometry("450x450")
    about.configure(bg="white")
    about.resizable(False, False)

    tk.Label(
        about,
        text="Student Managment System",
        font=("Segoe UI", 18, "bold"),
        bg="white",
        fg="#2563eb"
    ).pack(pady=15)

    info = """
      
      Developed by 
      Onkar Gatkul
      
      Department
      B.Sc. Computer Science

      College
      Annasaheb Magar Mahavidyalaya

      University
      Savitribai Phule Pune University

      © 2026 ALL Righrs Reserved
      """
    tk.Label(
        about,
        text=info,
        font=("Segoe UI", 11),
        bg="white",
        fg="#1e293b",
        justify="center"
    ).pack(pady=10)

    tk.Button(
        about,
        text="Close",
        command=about.destroy,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        width=12
    ).pack(pady=20)

def open_change_security_details():
    security_window = tk.Toplevel(root)
    security_window.title("Change Security Details")

    security_window.geometry("450x400")
    security_window.configure(bg="#111827")
    security_window.resizable(False, False)

    tk.Label(
        security_window,
        text="Change Security Details",
        font=("Segoe UI", 18, "bold"),
        bg="#111827",
        fg="white"
    ).pack(pady=20)

    tk.Label(
        security_window,
        text="Current Password",
        bg="#111827",
        fg="white"
    ).pack()

    password_entry = tk.Entry(
        security_window,
        show="*",
        width=35
    )
    password_entry.pack(pady=5)

    tk.Label(
        security_window,
        text="New Security Question",
        bg="#111827",
        fg="white"
    ).pack()

    question_entry = tk.Entry(
        security_window,
        width=35
    )
    question_entry.pack(pady=5)

    tk.Label(
        security_window,
        text="New Security Answer",
        bg="#111827",
        fg="white"
    ).pack()

    answer_entry = tk.Entry(
        security_window,
        width=35
    )
    answer_entry.pack(pady=5)

    def save_security_details():

        password = password_entry.get()
        question = question_entry.get().strip()
        answer = answer_entry.get().strip()

        if not password or not question or not answer:
            messagebox.showwarning(
                "Warning", "Please fill in all fields."
            )
            return

        updated = update_security_details(
            current_username,
            password,
            question,
            answer
        )
        if updated:
            messagebox.showinfo(
                "Success",
                "Security details updated successfully !"
            )
            security_window.destroy()
        else:
            messagebox.showerror(
                "Error",
                "Incorrect Current Password."
            )
    tk.Button(
        security_window,
        text="Updated Security Details",
        command=save_security_details,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        width=25,
        height=2
    ).pack(pady=20)

def open_settings():

    settings = tk.Toplevel(root)
    
    settings.title("Settings")
    settings.geometry("400x470")
    settings.configure(bg="#111827")
    settings.resizable(False, False)

    tk.Label(
        settings,
        text="Settings",
        font=("Segoe UI", 20, "bold"),
        bg="#111827",
        fg="white"
    ).pack(pady=20)

    tk.Button(
        settings,
        text="Backup Database",
        command=backup_database,
        width=25,
        height=2,
        bg="#2563eb",
        fg="white",
        font=("Arial",10,"bold")
    ).pack(pady=5)

    tk.Button(
        settings,
        text="Restore Database",
        command=restore_database,
        width=25,
        height=2,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI",10,"bold")
    ).pack(pady=5)

    tk.Button(
        settings,
        text="Change Password",
        command=open_change_password,
        width=25,
        height=2,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI",10,"bold")
    ).pack(pady=5)

    tk.Button(
        settings,
        text="Change Security Details",
        command=open_change_security_details,
        width=30,
        height=2,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI", 9, "bold")
    ).pack(pady=5)

    tk.Button(
        settings,
        text="About Project",
        command=open_about_project,
        width=24,
        height=2,
        bg="#2563eb",
        fg="white",
        font=("Segoe UI", 10, "bold")
    ).pack(pady=8)

    tk.Button(
        settings,
        text="Logout",
        command=root.destroy,
        width=25,
        height=2,
        bg="#dc2626",
        fg="white",
        font=("Segoe UI",10,"bold")
    ).pack(pady=15)
    
def create_gui():
    global root, current_role
    global student_table

    root = tk.Tk()

    root.title("Student Management System")
    root.geometry("1400x800")
    root.configure(bg="#f8fafc")

#=========================
# Header
#=========================
    header =tk.Frame(root, bg="#2563EB",
    height=70)
    header.pack(fill="x")

    logo = Image.open("Assets/logo.png")
    logo = logo.resize((50, 50))
    logo_img = ImageTk.PhotoImage(logo)

    logo_label = tk.Label(
        header,
        image=logo_img,
        bg="#2563eb"
    )
    logo_label.image = logo_img
    logo_label.pack(side="left", padx=(15,5), pady=10)

    title = tk.Label(
    header,
    text=" Student Management System",
    bg="#2563EB",
    fg="white",
    font=("Segoe UI", 22, "bold")
    )
    title.pack(side="left", padx=20, pady=15)

    college = tk.Label(
        header,
        text="Annasaheb Magar Mahavidyalaya * SPPU",
        bg="#2563eb",
        fg="white",
        font=("Segoe UI",10)
    )
    college.pack(side="left", padx=5, pady=15)

    def update_clock():

        now = datetime.now()

        current_time = now.strftime("%I:%M:%S %p")

        current_date = now.strftime("%A,%d-%m-%Y")

        clock_label.config(
            text=f"{current_time}\n{current_date}"
        )
        clock_label.after(1000,update_clock)

    def show_admin_menu():
        menu = tk.Menu(root, tearoff=0)
        menu.add_command(
            label="Settings",
            command=open_settings
        )

        menu.tk_popup(
            admin_label.winfo_rootx(),
            admin_label.winfo_rooty() + admin_label.winfo_height()
        )

    admin_frame = tk.Frame(header,bg="#1e293b")
    admin_frame.pack(side="right",
    padx=20, pady=10)

    admin_label = tk.Label(
        admin_frame,
        text=f"{current_role}",
        bg="#1a3c89",
        fg="white",
        font=("Segoe UI", 12, "bold"),
        padx=18,
        pady=8,
        relief="flat",
        bd=0,
        cursor="hand2"
    )
    admin_label.pack()

    admin_label.bind("<Button-1>", lambda
    e: show_admin_menu())

    clock_label = tk.Label(
            header,
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="white",
            justify="center"
        )
    clock_label.pack(
            side="right",
            padx=20
        )
    update_clock()

#Sidebar

    sidebar = tk.Frame(
    root,
    bg="#2563eb",
    width=250
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    global buttons

    if current_role is None:
        current_role = "Admin"

    if current_role == "Admin":
        buttons = [
            "Dashboard",
            "Add Student",
            "View Students",
            "Search Student",
            "Update Student",
            "Delete Student",
            "Add/Edit Marks",
            "Show result",
            "Subject Manager",
            "Class Manager"
        ]

    elif current_role == "Teacher":
        buttons = [
            "Dashboard",
            "Add Student",
            "View Students",
            "Search Student",
            "Update Student",
            "Add/Edit Marks",
            "Show result"
        ]

    elif current_role == "Principal":
        buttons = [
            "Dashboard",
            "View Students",
            "Search Student",
            "Show result"
        ]

# ==========================
# Sidebar Icons
# ==========================

    icon_files = {
        "Dashboard": "Dashboard.png",
        "Add Student": "Add_student.png",
        "View Students": "View_student.png",
        "Search Student": "Search_student.png",
        "Update Student": "Update.png",
        "Delete Student": "Delete.png",
        "Add/Edit Marks": "Add_edit.png",
        "Show result": "Show_result.png",
        "Subject Manager": "Subject_manager.png",
        "Class Manager": "Class_manager.png"
    }

# ==========================
# Rounded button function
# ==========================

    def create_sidebar_button(parent, text, icon_path, command):
        button_width = 226
        button_height = 54
        radius = 14

        canvas = tk.Canvas(
            parent,
            width=button_width,
            height=button_height,
            bg="#0f172a",
            highlightthickness=0,
            bd=0,
            cursor="hand2"
        )
        canvas.pack(
            fill="x",
            padx=12,
            pady=5
        )

        bg_color = "#ffffff"
        hover_color = "#dbeafe"
        text_color = "#1e293b"
        hover_text_color = "#2563eb"

        icon = None

        if icon_path and os.path.exists(icon_path):
            image = Image.open(icon_path)
            image = image.resize(
                (24, 24),
                Image.LANCZOS
            )

            icon = ImageTk.PhotoImage(image)
            canvas.icon_image = icon

        def draw_button(background, foreground):
            canvas.delete("all")

# --------------------------
# Rounded rectangular
# --------------------------

            canvas.create_polygon(
                radius, 0,
                button_width - radius, 0, button_width, radius,
                button_width, button_height - radius,
                button_width - radius, button_height,
                radius, button_height,
                0, radius,
                fill=background,
                outline=""
            )

            canvas.create_oval(
                0,
                0,
                radius * 2,
                radius * 2,
                fill=background,
                outline=""
            )

            canvas.create_oval(
                button_width - radius * 2,0,button_width,
                radius * 2,
                fill=background,
                outline=""
            )

            canvas.create_oval(
                0,
                button_height - radius * 2,
                radius * 2,
                button_height,
                fill=background,
                outline=""
            )

            canvas.create_oval(
                button_width - radius * 2,
                button_height - radius * 2,
                button_width,
                button_height,
                fill=background,
                outline=""
            )

            if icon:
                canvas.create_image(
                    27,
                    button_height // 2,
                    image=icon,
                    anchor="center"
                )

            canvas.create_text(
                55,
                button_height // 2,
                text=text,
                fill=foreground,
                anchor="w",
                font=("Segoe UI", 11, "bold"),
            )

        draw_button(
            bg_color,
            text_color
        )

# ==========================
# Hover Effects
# ==========================

        def on_enter(event):
            draw_button(
                hover_color,
                hover_text_color
            )

        def on_leave(event):
            draw_button(
                bg_color,
                text_color
            )

        def on_click(event):
            if command:
                command()

        canvas.bind(
            "<Enter>",
            on_enter
        )

        canvas.bind(
            "<Leave>",
            on_leave
        )

        canvas.bind(
            "<Button-1>",
            on_click
        )

        canvas.button_command = command

        return canvas

# ==========================
# Sidebar Buttons
# ==========================

    for item in buttons:

        if item == "Dashboard":
            cmd = lambda: None

        elif item == "Add Student":
            cmd = open_add_student
        elif item == "View Students":
            cmd = open_view_students
        elif item == "Search Student":
            cmd = open_search_student
        elif item == "Update Student":
            cmd = open_update_student
        elif item == "Delete Student":
            cmd = open_delete_student
        elif item == "Add/Edit Marks":
            cmd = open_add_marks
        elif item == "Show result":
            cmd = open_show_result
        elif item == "Subject Manager":
            cmd = lambda:open_subject_manager(root)
        elif item == "Class Manager":
            cmd = lambda:open_class_manager(root)
        elif item == "Change Password":
            open_change_password
        else:
            cmd = None

        icon_path = None

        if item in icon_files:
            icon_path = os.path.join(
                "Assets",
                icon_files[item]
            )

        create_sidebar_button(
            sidebar,
            item,
            icon_path,
            cmd
        )

# ==========================
# Main Dashboard
# ==========================

    main = tk.Frame(root, bg="#F8fafc")
    main.pack(side="left", fill="both", expand=True)

    welcome = tk.Label(
    main,
    text="Dashboard Overview",
    bg="#F8fafc",
    fg="#0f172a",
    font=("Segoe UI Semibold", 18)
    )

    welcome.pack(pady=(10, 15))

# ==========================
# Card Frame
# ==========================

    card_frame = tk.Frame(main, bg="#F5F7FA")
    card_frame.pack(pady=20)

    student_card = tk.Frame(card_frame, bg="#2563EB", width=170, height=90)
    student_card.grid(row=0, column=0, padx=15)

    class_card = tk.Frame(card_frame, bg="#16A34A", width=180, height=90)
    class_card.grid(row=0, column=1, padx=15)

    subject_card = tk.Frame(card_frame, bg="#dc2626", width=180, height=90)
    subject_card.grid(row=0, column=2, padx=15)

    result_card = tk.Frame(card_frame, bg="#7c3aed", width=180, height=90)
    result_card.grid(row=0, column=3, padx=15)

# Card 1
    card1 = tk.Frame(card_frame, bg="#2563eb", width=220, height=150, relief="raised", bd=2)
    card1.grid(row=0, column=0, padx=18, pady=18)
    card1.grid_propagate(False)

    tk.Label(card1,
         text="Total Students",
         bg="white",
         font=("Segoe UI", 14, "bold")).pack(pady=(10))

    tk.Label(card1,
         text=str(total_students()),
         bg="#2563eb",
         fg="white",
         font=("Segoe UI", 28, "bold")
         ).pack()

# Card 2
    card2 = tk.Frame(card_frame, bg="#16a34a", width=250, height=150, relief="raised", bd=2)
    card2.grid(row=0, column=1, padx=18, pady=18)
    card2.grid_propagate(False)

    tk.Label(card2,
         text="Passed Students",
         bg="white",
         font=("Segoe UI", 14, "bold")).pack(pady=10)

    tk.Label(card2,
         text=str(passed_students()),
         bg="#16a34a",
         fg="white",
         font=("Segoe UI", 28, "bold")).pack()

# Card 3
    card3 = tk.Frame(card_frame, bg="#dc2626", width=245, height=150, relief="raised", bd=2)
    card3.grid(row=0, column=2, padx=18, pady=18)
    card3.grid_propagate(False)

    tk.Label(card3,
         text="Failed Students",
         bg="white",
         font=("Segoe UI", 14, "bold")).pack(pady=10)

    tk.Label(card3,
         text=str(Failed_students()),
         bg="#dc2626",
         fg="white",
         font=("Segoe UI", 28, "bold")).pack()

#card4
    card4 = tk.Frame(card_frame, bg="#7c3aed", width=250, height=150, relief="raised", bd=2)
    card4.grid(row=0, column=3, padx=18, pady=18)
    card4.grid_propagate(False)

    tk.Label(card4,
         text="Pass Percentage",
         bg="white",
         font=("Segoe UI", 14, "bold")
    ).pack(pady=10)

    tk.Label(card4,
         text=f"{pass_percentage()}%",
         bg="#7c3aed",
         fg="white",
         font=("Segoe UI", 28, "bold")
    ).pack()

# ==========================
# Student Table
# ==========================
    table_frame = tk.Frame(main, bg="#F5F7FA")
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)

    columns = (
        "roll",
        "name",
        "class_name",
        "total",
        "percentage",
        "grade"
    )

    student_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    for col in columns:
        student_table.heading(col, text=col.capitalize())
        student_table.column(col, width=120, anchor="center")

    student_table.pack(fill="both", expand=True)

    load_students()

    footer = tk.Label(
        main,
        text="Student Management System Pro Version",
        bg="#111827",
        fg="white",
        font=("Segoe UI", 9)
        )
    footer.pack(side="bottom", fill="x")
    root.mainloop()