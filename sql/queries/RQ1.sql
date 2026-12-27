SELECT 
    t.last_name,
    t.first_name,
    t.middle_name,
    s.subject_name,
    c.grade,
    c.letter
FROM Teacher t
LEFT JOIN Teaching_Load tl ON t.id_teacher = tl.id_teacher
LEFT JOIN Subject s ON tl.id_subject = s.id_subject
LEFT JOIN Class c ON tl.id_class = c.id_class
WHERE t.birth_date = (
    SELECT MAX(birth_date) FROM Teacher
);