SELECT 
    c.grade,
    c.letter,
    s.last_name,
    s.first_name,
    avg_table.avg_grade
FROM Student s
JOIN Class c ON s.id_class = c.id_class

JOIN (
    SELECT 
        s2.id_student,
        s2.id_class,
        AVG(j2.grade) AS avg_grade
    FROM Student s2
    JOIN Journal j2 ON s2.id_student = j2.id_student
    GROUP BY s2.id_student, s2.id_class
) avg_table 
    ON avg_table.id_student = s.id_student

JOIN (
    SELECT 
        id_class,
        MAX(avg_grade) AS max_grade
    FROM (
        SELECT 
            s3.id_student,
            s3.id_class,
            AVG(j3.grade) AS avg_grade
        FROM Student s3
        JOIN Journal j3 ON s3.id_student = j3.id_student
        GROUP BY s3.id_student, s3.id_class
    ) t
    GROUP BY id_class
) best
    ON best.id_class = c.id_class
   AND best.max_grade = avg_table.avg_grade

ORDER BY c.grade, c.letter;