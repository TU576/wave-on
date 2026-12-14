from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET grade = 60
    WHERE grade < 60;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)