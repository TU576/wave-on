from mysqlconnector import *

cursor.execute("""
    UPDATE students
    SET name ="Алибек"
    WHERE id = 1;
""")

db.commit()

cursor.execute("""
    SELECT * FROM students;
""")

students_list = cursor.fetchall()
print(students_list)