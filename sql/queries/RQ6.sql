UPDATE Student
SET id_class = (
    SELECT c2.id_class
    FROM Class c1
    JOIN Class c2 ON c2.grade = c1.grade + 1 AND c2.letter = c1.letter
    WHERE c1.id_class = Student.id_class
)
WHERE id_student = 1;