DROP PROCEDURE IF EXISTS GetStudentStatistics;

DELIMITER //

CREATE PROCEDURE GetStudentStatistics(
    IN p_id_student INT
)
BEGIN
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

    SELECT 
        s.last_name,
        s.first_name,
        s.middle_name,
        COUNT(j.id_journal) AS total_grades,
        AVG(j.grade) AS avg_grade,
        MIN(j.grade) AS min_grade,
        MAX(j.grade) AS max_grade
    FROM Student s
    LEFT JOIN Journal j ON s.id_student = j.id_student
    WHERE s.id_student = p_id_student
    GROUP BY s.id_student;
END//

DELIMITER ;

CALL GetStudentStatistics(5);

CALL GetStudentStatistics(-3);