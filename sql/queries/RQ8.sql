SELECT 
    c.grade,
    c.letter,
    ROUND(AVG(j.grade), 2) AS avg_class_grade
FROM Class c
JOIN Student s ON c.id_class = s.id_class
JOIN Journal j ON s.id_student = j.id_student
GROUP BY c.id_class
ORDER BY avg_class_grade DESC;