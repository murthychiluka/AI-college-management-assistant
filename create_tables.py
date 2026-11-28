from database.connection import get_connection

try:
    connection = get_connection()
    cursor = connection.cursor()

    with open("sql/schema.sql", "r") as file:
        sql_script = file.read()

    # Execute table creation
    cursor.execute(sql_script)

    print("Students table created successfully!")

    cursor.close()
    connection.close()

except Exception as e:
    print("Error:", e)