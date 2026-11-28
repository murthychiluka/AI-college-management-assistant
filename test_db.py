from database.connection import get_connection

try:

    connection = get_connection()

    print("Connected to Amazon RDS MySQL!")

    cursor = connection.cursor()

    cursor.execute("CREATE DATABASE CollegeDB")

    print("CollegeDB database created successfully!")

    cursor.close()
    connection.close()

except Exception as e:

    print("Error:", e)