

from mysqlconnector import *


# Удаление старой базы данных
cursor.execute("DROP DATABASE IF EXISTS university")

# Создание базы данных
cursor.execute("""
    CREATE DATABASE university
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci
""")

cursor.execute("USE university")

# Создание таблицы групп
cursor.execute("""
    CREATE TABLE un_group (
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(100),
        faculty VARCHAR(100),
        date VARCHAR(100)
    )
""")

# Создание таблицы студентов
cursor.execute("""
    CREATE TABLE students (
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(100),
        age INT,
        grade INT,
        group_id INT,
        FOREIGN KEY (group_id) REFERENCES un_group(id)
    )
""")

# Данные групп
groups = [
    ("ПИ-1-24", "Программная инженерия", "2024"),
    ("ИС-2-24", "Информационные системы", "2024"),
    ("ИБ-3-24", "Информационная безопасность", "2024")
]

# Добавление групп
cursor.executemany("""
    INSERT INTO un_group (name, faculty, date)
    VALUES (%s, %s, %s)
""", groups)

# Данные студентов
students = [
    # Первая группа
    ("Али", 18, 95, 1),
    ("Асан", 19, 85, 1),
    ("Айдана", 18, 90, 1),
    ("Нурбек", 20, 75, 1),
    ("Алина", 19, 88, 1),
    ("Бекзат", 18, 65, 1),
    ("Дастан", 20, 98, 1),
    ("Айбек", 19, 72, 1),
    ("Айым", 18, 92, 1),
    ("Эрлан", 20, 55, 1),

    # Вторая группа
    ("Руслан", 19, 78, 2),
    ("Медер", 20, 82, 2),
    ("Аружан", 18, 96, 2),
    ("Нурлан", 21, 60, 2),
    ("Аделя", 19, 89, 2),
    ("Темир", 18, 45, 2),
    ("Эмир", 20, 76, 2),
    ("Амина", 19, 100, 2),
    ("Бакыт", 21, 68, 2),
    ("Диана", 18, 91, 2),

    # Третья группа
    ("Адилет", 20, 87, 3),
    ("Самат", 19, 73, 3),
    ("Жанара", 18, 94, 3),
    ("Ильяс", 21, 58, 3),
    ("Малика", 19, 83, 3),
    ("Арсен", 20, 77, 3),
    ("Улан", 18, 49, 3),
    ("Сезим", 19, 97, 3),
    ("Азат", 21, 69, 3),
    ("Элина", 18, 86, 3)
]

# Добавление студентов
cursor.executemany("""
    INSERT INTO students (name, age, grade, group_id)
    VALUES (%s, %s, %s, %s)
""", students)

# Сохранение изменений
db.commit()

# Проверка количества групп
cursor.execute("SELECT COUNT(*) FROM un_group")
group_count = cursor.fetchone()[0]

# Проверка количества студентов
cursor.execute("SELECT COUNT(*) FROM students")
student_count = cursor.fetchone()[0]

print("База данных успешно восстановлена!")
print("Количество групп:", group_count)
print("Количество студентов:", student_count)

# Вывод студентов вместе с группами
cursor.execute("""
    SELECT s.id, s.name, s.age, s.grade, g.name
    FROM students AS s
    JOIN un_group AS g
    ON s.group_id = g.id
""")

for student in cursor.fetchall():
    print(student)

# Закрытие подключения
cursor.close()
db.close()