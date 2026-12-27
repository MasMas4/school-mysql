SELECT 
    c.grade,
    ROUND(SUM(CASE WHEN s.gender = 'M' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS percent_boys,
    ROUND(SUM(CASE WHEN s.gender = 'F' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS percent_girls
FROM Student s
JOIN Class c ON s.id_class = c.id_class
GROUP BY c.grade;