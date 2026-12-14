import mysql.connector

# Подключение к MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="(_K75N74B3K_)",
    database="university",
    port=3306
)

cursor = db.cursor()