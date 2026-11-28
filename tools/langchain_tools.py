
from langchain.tools import tool

from tools.student_tools import (
    add_student,
    get_all_students,
    update_student,
    delete_student
)


# CREATE tool
@tool
def add_student_tool(name: str, age: int, course: str) -> str:
    """Add a new student with name, age and course."""
    return add_student(name, age, course)


# READ tool
@tool
def get_all_students_tool() -> str:
    """Retrieve and display all students from the database."""

    students = get_all_students()

    if not students:
        return "No students found in the database."

    return "\n".join(str(student) for student in students)


# UPDATE tool
@tool
def update_student_tool(
    student_id: int,
    name: str,
    age: int,
    course: str
) -> str:
    """Update an existing student's name, age and course using student ID."""

    return update_student(student_id, name, age, course)


# DELETE tool
@tool
def delete_student_tool(student_id: int) -> str:
    """Delete a student from the database using student ID."""

    return delete_student(student_id)
