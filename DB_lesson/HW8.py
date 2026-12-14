from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET group_id = 3
    WHERE id = 7;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)