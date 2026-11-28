
from tools.student_tools import (
    add_student,
    get_all_students,
    update_student,
    delete_student
)

# CREATE
print("\n--- Adding Student ---")
print(add_student("Rahul", 20, "Computer Science"))

# READ
print("\n--- All Students ---")
students = get_all_students()

for student in students:
    print(student)

# UPDATE
print("\n--- Updating Student ---")
print(update_student(1, "Rahul Kumar", 21, "Data Science"))

# DELETE
print("\n--- Deleting Student ---")
print(delete_student(1))
