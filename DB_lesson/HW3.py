from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET grade = 100
    WHERE id = 3;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)