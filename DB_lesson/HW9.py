from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET group_id = 1
    WHERE id IN (13,18);
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)