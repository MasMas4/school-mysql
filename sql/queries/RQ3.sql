SELECT 
    t.last_name,
    t.first_name,
    t.middle_name
FROM Teacher t
JOIN Class c ON t.id_teacher = c.id_teacher
WHERE c.grade = 5
  AND c.letter = 'A';