from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET age = age + 1;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)