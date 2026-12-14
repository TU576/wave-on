from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET group_id = 2
    WHERE id = 1;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)