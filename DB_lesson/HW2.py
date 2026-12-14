from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET age = 21
    WHERE id = 2;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)