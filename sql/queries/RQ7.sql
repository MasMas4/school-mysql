-- 1. Статистика ученика
SELECT 
    s.last_name,
    s.first_name,
    s.middle_name,
    COUNT(j.id_journal) AS total_grades,
    AVG(j.grade) AS avg_grade,
    MIN(j.grade) AS min_grade,
    MAX(j.grade) AS max_grade
FROM Student s
LEFT JOIN Journal j ON s.id_student = j.id_student
WHERE s.id_student = 1
GROUP BY s.id_student;