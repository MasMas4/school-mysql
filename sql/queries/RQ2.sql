SELECT 
    t.last_name
FROM Teacher t
JOIN Teaching_Load tl ON t.id_teacher = tl.id_teacher
JOIN Class c ON tl.id_class = c.id_class
JOIN Subject s ON tl.id_subject = s.id_subject
WHERE c.grade = 5
  AND c.letter = 'A'
  AND s.subject_name = 'Математика';