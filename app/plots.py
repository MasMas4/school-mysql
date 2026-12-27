import os
import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DATABASE", "school"),
)

query1 = """
SELECT
    c.grade,
    c.letter,
    ROUND(AVG(j.grade), 2) AS avg_grade
FROM Class c
JOIN Student s ON c.id_class = s.id_class
JOIN Journal j ON s.id_student = j.id_student
GROUP BY c.id_class
ORDER BY avg_grade DESC;
"""

df1 = pd.read_sql(query1, conn)

plt.figure(figsize=(10, 6))
plt.bar(df1['grade'].astype(str) + df1['letter'], df1['avg_grade'])
plt.xlabel('Класс')
plt.ylabel('Средний балл')
plt.title('Средняя успеваемость по классам')
plt.show()

query2 = """
SELECT
    gender,
    COUNT(*) AS total
FROM Student
GROUP BY gender;
"""

df2 = pd.read_sql(query2, conn)

plt.figure(figsize=(7, 7))
plt.pie(df2['total'], labels=df2['gender'], autopct='%1.1f%%')
plt.title('Распределение учеников по полу')
plt.show()

query3 = """
SELECT
    t.last_name,
    COUNT(j.id_journal) AS grades_count
FROM Teacher t
JOIN Journal j ON t.id_teacher = j.id_teacher
GROUP BY t.id_teacher
ORDER BY grades_count DESC;
"""

df3 = pd.read_sql(query3, conn)

plt.figure(figsize=(10, 6))
plt.plot(df3['last_name'], df3['grades_count'], marker='o')
plt.xlabel('Преподаватель')
plt.ylabel('Количество оценок')
plt.title('Активность преподавателей в журнале')
plt.grid(True)
plt.show()

conn.close()
