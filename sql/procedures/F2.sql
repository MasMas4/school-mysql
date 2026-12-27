DROP PROCEDURE IF EXISTS GetTeachersByClassAndSubject;

DELIMITER //

CREATE PROCEDURE GetTeachersByClassAndSubject(
    IN p_grade INT,
    IN p_letter VARCHAR(5),
    IN p_subject_name VARCHAR(100)
)
BEGIN
    IF p_grade IS NULL OR p_letter IS NULL OR p_subject_name IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: input parameters cannot be NULL';
    END IF;

    IF p_grade <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: grade must be positive';
    END IF;

    SELECT 
        t.last_name
    FROM Teacher t
    JOIN Teaching_Load tl ON t.id_teacher = tl.id_teacher
    JOIN Class c ON tl.id_class = c.id_class
    JOIN Subject s ON tl.id_subject = s.id_subject
    WHERE c.grade = p_grade
      AND c.letter = p_letter
      AND s.subject_name = p_subject_name;
END//

DELIMITER ;

CALL GetTeachersByClassAndSubject(5, 'A', 'Математика');

CALL GetTeachersByClassAndSubject(6, 'B', 'Физика');

CALL GetTeachersByClassAndSubject(NULL, 'A', 'Математика');