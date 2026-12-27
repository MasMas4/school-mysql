SELECT 
    t.last_name,
    t.first_name,
    t.middle_name,
    COUNT(j.id_journal) AS total_grades_given
FROM Teacher t
JOIN Journal j ON t.id_teacher = j.id_teacher
GROUP BY t.id_teacher
ORDER BY total_grades_given DESC;