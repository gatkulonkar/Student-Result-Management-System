import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    roll INTEGER PRIMARY KEY,
    name TEXT,
    class_name TEXT,
    python INTEGER,
    java INTEGER,
    ds INTEGER,
    maths INTEGER,
    english INTEGER,
    total INTEGER,
    percentage REAL,
    grade TEXT,
    photo TEXT
    
)
""")
conn.commit()
conn.close()

import sqlite3

def create_users_table():
    conn = sqlite3.connect("student.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT,
        security_question TEXT,
        security_answere TEXT
    )
    """)
    conn.commit()
    conn.close()

def insert_default_users():
    conn = sqlite3.connect("student.db")
    cur = conn.cursor()

    users = [
        ("admin", "admin123", "Admin"),
        ("teacher", "teacher123", "Teacher"),
        ("principal", "principal123", "Principal",
         "What is your favourite colour?", "Orange")
    ]

    for user in users:
        try:
            cur.execute(
                """INSERT INTO users(username,password,role,security_question,security_answer)VALUES(?,?,?,?,?)""",
                user
            )
        except:
            pass
    conn.commit()
    conn.close()

import sqlite3

def update_classes_table():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "ALTER TABLE classes ADD COLUMN strength INTEGER"
        )
        conn.commit()
    except:
        pass

    conn.close()

def get_student_count():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    conn.close()
    return count

def add_student(roll, name, class_name, python, java, ds, maths, english, photo):
    total = python + java + ds + maths + english
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B+"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    conn = sqlite3.connect("student.db",
    timeout=10)
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO students(roll, name, class_name,
    python, java, ds, maths, english, total, percentage, grade, photo)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",

   (
    roll,
    name,
    class_name,
    python,
    java,
    ds,
    maths,
    english,
    total,
    percentage,
    grade,
    photo
   ))
    conn.commit()
    conn.close()
    return True

def add_photo_column():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    try:
        cursor.execute("ALTER TABLE students ADD COLUMN photo TEXT")
        conn.commit()
        print("Photo column added successfully.")
    except sqlite3.OperationalError:
        print("Photo column already exists.")
    conn.close()

def get_all_students():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_student(roll):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE roll = ?",
    (roll,))

    conn.commit()
    conn.close()
def update_student(roll, name,
    class_name, python, java, ds, maths, english):
    total = python +java + ds + maths + english
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B+"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    print("updating roll:", roll)
    cursor.execute("""
        UPDATE students
        SET name=?,
            class_name=?,
            python=?,
            java=?,
            ds=?,
            maths=?,
            english=?,
            total=?,
            percentage=?,
            grade=?
        WHERE roll=?""",
        (
            name,
            class_name,
            python,
            java,
            ds,
            maths,
            english,
            total,
            percentage,
            grade,
            roll
        ))
    conn.commit()
    conn.close()
    return True
def get_student_result(roll):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM students
        WHERE roll = ?
        """, (roll,))
    
    student = cursor.fetchone()
    conn.close()
    return student

def update_marks(roll, python, java, ds, maths, english):

    total = python + java + ds + maths + english
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B+"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET python=?,
            java=?,
            ds=?,
            maths=?,
            english=?,
            total=?,
            percentage=?,
            grade=?
        WHERE roll=?
    """, (
        python,
        java,
        ds,
        maths,
        english,
        total,
        percentage,
        grade,
        roll
    ))
def create_subject_table():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(""" CREATE TABLE IF NOT EXISTS subjects(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
                class_name TEXT,
                subject_name TEXT
                   )
                   """)
    conn.commit()
    conn.close()

def create_table():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS class_subjects(
                class_name TEXT,
                subject1 TEXT,
                subject2 TEXT,
                subject3 TEXT,
                subject4 TEXT,
                subject5 TEXT
                )
                """)
    conn.commit()
    conn.close()

def add_class_subjects(class_name,
    s1, s2, s3, s4, s5):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO
    class_subjects
    VALUES(?,?,?,?,?,?)
    """,(class_name,s1,s2,s3,s4,s5))

    conn.commit()
    conn.close()

def get_class_subjects(class_name):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM class_subjects
    WHERE class_name=?
    """,(class_name,))

    data = cursor.fetchone()
    conn.close()
    return data
    return True
    create_subject_table()

def add_subject(class_name,
    subject_name):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO subjects(class_name,
    subject_name)
        VALUES(?, ?)
        """, (class_name, subject_name))
    conn.commit()
    conn.close()

def get_subjects(class_name):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT subject_name
    FROM subjects
    WHERE class_name=?
    """, (class_name,))

    data = cursor.fetchall()
    conn.close()
    return [row[0] for row in data]

def delete_subject(class_name,subject_name):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM subjects
    WHERE class_name=? AND
    subject_name=?
    """, (class_name,subject_name))
    conn.commit()
    conn.close()
    
def create_class_table():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS
        classes(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   class_name TEXT UNIQUE,
                   class_teacher TEXT,
                   strength INTEGER
                )
            """)
    conn.commit()
    conn.close()

def add_class(class_name, teacher, strength):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO classes(class_name, class_teacher, strength) VALUES(?,?,?)",
        (class_name, teacher, strength)
    )
    conn.commit()
    conn.close()

def delete_class(class_id):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM classes WHERE id=?",
        (class_id,)
    )

    conn.commit()
    conn.close()

def create_users_table():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        security_question TEXT,
        security_answer TEXT
    )
    """)
    conn.commit()
    conn.close()

def update_users_table():
    conn = sqlite3.connect("student.db")
    cur = conn.cursor()

    try:
        cur.execute("ALTER TABLE users ADD COLUMN security_question TEXT")
    except:
        pass

    try:
        cur.execute("ALTER TABLE users ADD COLUMN security_answer TEXT")
    except:
        pass
    conn.commit()
    conn.close()

def insert_default_users():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    users = [
        ("admin", "admin123", "Admin",
         "What is your favourite colour?", "Orange"),

        ("teacher", "teacher123", "Teacher",
         "What is your favourite colour?", "Orange"),

        ("principal", "principal123", "Principal",
         "What is your favourite colour?", "Orange")
    ]
    cursor.executemany("""
    INSERT OR IGNORE INTO users
    (username, password, role,
    security_question, security_answer)
    VALUES(?, ?, ?, ?, ?)
    """, users)

    conn.commit()
    conn.close()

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

def change_password(username,old_password, new_password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, old_password)
    )

    user = cursor.fetchone()

    if user:
        cursor.execute(
            "UPDATE users SET password=? WHERE username=?",
            (new_password, username)
        )
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False

create_users_table()
insert_default_users()

def update_security_details(username, password, question, answer):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE users
        SET security_question=?, security_answer=?
        WHERE username=? AND password=?
    """, (question, answer, username, password))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    return updated > 0