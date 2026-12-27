DROP PROCEDURE IF EXISTS GetClassTeacher;

DELIMITER //

CREATE PROCEDURE GetClassTeacher(
    IN p_grade INT,
    IN p_letter VARCHAR(5)
)
BEGIN
    IF p_grade IS NULL OR p_letter IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: input parameters cannot be NULL';
    END IF;

    IF p_grade NOT BETWEEN 1 AND 7 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: invalid grade value';
    END IF;

    SELECT 
        t.last_name,
        t.first_name,
        t.middle_name
    FROM Teacher t
    JOIN Class c ON t.id_teacher = c.id_teacher
    WHERE c.grade = p_grade
      AND c.letter = p_letter;
END//

DELIMITER ;

CALL GetClassTeacher(5, 'A');

CALL GetClassTeacher(8, 'A');