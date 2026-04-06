import sqlite3

def connect():
    conn = sqlite3.connect('school.db')
    return conn

def create_student_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER
        )
        '''
    )
    conn.commit()
    conn.close()

def create_enrollment_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS enrollments(
            id INTEGER PRIMARY KEY,
            subject_name TEXT,
            student_id INTEGER,
            FOREIGN KEY(student_id) REFERENCES students(id)
        )
        """
    )
    conn.commit()
    conn.close()

def create_student(name, age):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO students(name, age) VALUES (?, ?)
        """,
        (name, age)
    )
    conn.commit()
    conn.close()

def list_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT * FROM students
        """
    )
    students = cursor.fetchall()
    for student in students:
        print(student)
    conn.commit()
    conn.close()

def create_enrollment(student_id, subject_name):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO enrollments(student_id, subject_name) VALUES (?, ?)
        """,
        (student_id, subject_name)
    )
    conn.commit()
    conn.close()

def list_enrollments():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT enrollments.id, students.name, enrollments.subject_name FROM enrollments
        JOIN students ON enrollments.student_id = students.id
        """
    )
    enrollments = cursor.fetchall()
    for enrollment in enrollments:
        print(enrollment)
    conn.commit()
    conn.close()