import sqlite3
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

def add_student():
    roll = int(input("Enter Roll Number: "))

    name = input("Enter Student Name: ")
    class_name = input("Enter Class: ")

    cursor.execute("""INSERT INTO students(roll, name, class_name,
    python, java, ds, maths, english, total, percentage, grade)
    VALUES (?, ?, ?, 0, 0, 0, 0, 0, 0, 0, "")""",
    
    (roll, name, class_name))

    conn.commit()

    print("Student Added Successfully!")
def view_students():
    cursor.execute("SELECT roll,name,class_name FROM students")

    students = cursor.fetchall()

    print("\nStudent List")
    print("-"*35)

    for student in students:
        print("Roll :", student[0])
        print("Name :", student[1])
        print("Class :", student[2])
        print("-"*35)
def search_student():
    roll = int(input("Enter Roll Number to search: "))

    cursor.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    student = cursor.fetchone()

    if student:
        print("\nStudent Found")
        print("-----------------------")
        print("Roll Number :",student[0])
        print("Name     :",student[1])
        print("Class    :",student[2])
    else:
        print("Student No Found !")
def update_student():
    roll =int(input("Enter Roll Number to Update: "))

    cursor.execute("SELECT * FROM students where roll = ?", (roll,))
    student = cursor.fetchone()

    if student:
        new_name = input("Enter New Name: ")
        new_class = input("Enter New Class: ")
        cursor.execute("Update students SET name=?, class_name=? Where roll=?",
        (new_name, new_class, roll))
        conn.commit()
        print("Student Updated Successfully!")
    else:
        print("Student Not Found")
def delete_student():
        roll = int(input("Enter Roll Number to Delete: "))
        cursor.execute("select * from students where roll =?",(roll,))
        student = cursor.fetchone()
        if student:
            cursor.execute("Delete from students where roll = ?", (roll,))
            conn.commit()
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")
def add_marks():
    roll =int(input("Enter Roll Number: "))
    cursor.execute("select * from students where roll = ?", (roll,))
    student = cursor.fetchone()
    if student:
        python =int(input("python Marks: "))
        java = int(input("Java Marks: "))
        ds = int(input("DS Marks: "))
        Maths = int(input("Maths Marks: "))
        english = int(input("English Marks: "))

        total = python + java + ds + Maths + english
        percentage =total / 5

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B+"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "c"
        elif percentage >= 40:
            grade = "d"
        else:
            grade = "Fail"

        cursor.execute("""UPDATE students SET python=?, java=?, ds=?, maths=?, english=?, total=?, percentage=?, grade=?
        where roll=?""",(python, java, ds, Maths, english, total, percentage, grade, roll))
        conn.commit()
        print("Marks Added Successfully!")
    else:
        print("Student Not Found!")
def show_result():
    roll = int(input("Enter Roll Number: "))
    cursor.execute("Select *From students Where roll = ?", (roll,))
    student = cursor.fetchone()

    if student:
        print("\n" + "=" * 45)
        print("            STUDENT RESULT")
        print("=" * 45)
        print(f"Roll Number : {student[0]}")
        print(f"Name : {student[1]}")
        print(f"Class : {student[2]}")
        print("-" * 45)
        print(f"Python : {student[3]}")
        print(f"java : {student[4]}")
        print(f"DS : {student[5]}")
        print(f"Maths : {student[6]}")
        print(f"English : {student[7]}")
        print("-" * 45)
        print(f"Total : {student[8]}")
        print(f"Percentage : {student[9]} %")
        print(f"Grade : {student[10]}")
        print("=" * 45)
    else:
        print("Student Not Found!")
 #Menu function
def menu():
    while True:
        print("\n===== Student Result Management System =====")
        print("1. Add Students")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Marks")
        print("7. Show Result")
        print("8. Exit")

        choice = input("Enter Your Choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            add_marks()
        elif choice == "7":
            show_result()
        elif choice=="8":
            conn.close()
            print("Thank you!")
            break
        else:
            print("This option will be added in the next step.")
menu()