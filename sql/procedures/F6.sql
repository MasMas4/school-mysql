DROP PROCEDURE IF EXISTS PromoteStudent;

DELIMITER //

CREATE PROCEDURE PromoteStudent(
    IN p_id_student INT
)
BEGIN
    DECLARE v_rows INT DEFAULT 0;

    IF p_id_student IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: student id cannot be NULL';
    END IF;

    IF p_id_student <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: invalid student id';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM Student WHERE id_student = p_id_student) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: student not found';
    END IF;

    UPDATE Student
    SET id_class = (
        SELECT c2.id_class
        FROM Class c1
        JOIN Class c2 
            ON c2.grade = c1.grade + 1 
           AND c2.letter = c1.letter
        WHERE c1.id_class = Student.id_class
        LIMIT 1
    )
    WHERE id_student = p_id_student;

    SET v_rows = ROW_COUNT();

    IF v_rows = 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: student was not promoted (no next class found)';
    ELSE
        SELECT 'Student successfully promoted' AS message;
    END IF;
END//

DELIMITER ;

CALL PromoteStudent(3);

CALL PromoteStudent(-5);