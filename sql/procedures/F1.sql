DROP PROCEDURE IF EXISTS GetTeacherLoadByBirthDate;

DELIMITER //

CREATE PROCEDURE GetTeacherLoadByBirthDate(IN p_birth_date DATE)
BEGIN
    IF p_birth_date IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: birth_date is NULL';
    ELSEIF p_birth_date > CURDATE() THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: birth_date cannot be in future';
    END IF;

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
    WHERE t.birth_date = p_birth_date;
END//

DELIMITER ;

CALL GetTeacherLoadByBirthDate('1990-05-09');

CALL GetTeacherLoadByBirthDate(NULL);