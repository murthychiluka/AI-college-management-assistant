
from database.connection import get_connection


# 1. CREATE - Add a new student
def add_student(name, age, course):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO Students (Name, Age, Course)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, age, course))

        connection.commit()

        student_id = cursor.lastrowid

        return f"Student added successfully! Student ID: {student_id}"

    finally:
        cursor.close()
        connection.close()


# 2. READ - Get all students
def get_all_students():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = "SELECT * FROM Students"

        cursor.execute(query)

        students = cursor.fetchall()

        return students

    finally:
        cursor.close()
        connection.close()


# 3. UPDATE - Update student details
def update_student(student_id, name, age, course):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            UPDATE Students
            SET Name = %s, Age = %s, Course = %s
            WHERE Student_ID = %s
        """

        cursor.execute(query, (name, age, course, student_id))

        connection.commit()

        if cursor.rowcount == 0:
            return "Student not found or no changes made."

        return "Student updated successfully!"

    finally:
        cursor.close()
        connection.close()


# 4. DELETE - Delete a student
def delete_student(student_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM Students
            WHERE Student_ID = %s
        """

        cursor.execute(query, (student_id,))

        connection.commit()

        if cursor.rowcount == 0:
            return "Student not found."

        return "Student deleted successfully!"

    finally:
        cursor.close()
        connection.close()
