DROP PROCEDURE IF EXISTS GetStudentsByEnrollmentDate;

DELIMITER //

CREATE PROCEDURE GetStudentsByEnrollmentDate(
    IN p_base_date DATE,
    IN p_years INT
)
BEGIN
    IF p_base_date IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: base_date cannot be NULL';
    END IF;

    IF p_years NOT BETWEEN 1 AND 11 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: invalid years range';
    END IF;

    SELECT 
        last_name,
        first_name,
        middle_name,
        enrollment_date
    FROM Student
    WHERE enrollment_date <= DATE_SUB(p_base_date, INTERVAL p_years YEAR);
END//

DELIMITER ;

CALL GetStudentsByEnrollmentDate('2026-05-01', 5);

CALL GetStudentsByEnrollmentDate('2026-05-01', 15);