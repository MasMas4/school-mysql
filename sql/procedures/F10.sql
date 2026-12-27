DROP PROCEDURE IF EXISTS GetBestStudentsByClass;

DELIMITER //

CREATE PROCEDURE GetBestStudentsByClass(
    IN p_min_grade INT,
    IN p_max_grade INT
)
BEGIN
    IF p_min_grade IS NULL OR p_max_grade IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: grade bounds cannot be NULL';
    END IF;

    IF p_min_grade NOT BETWEEN 1 AND 7 OR p_max_grade NOT BETWEEN 1 AND 7 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: grade must be between 1 and 7';
    END IF;

    IF p_min_grade > p_max_grade THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: min grade cannot be greater than max grade';
    END IF;

    SELECT 
        c.grade,
        c.letter,
        s.last_name,
        s.first_name,
        avg_table.avg_grade
    FROM Student s
    JOIN Class c ON s.id_class = c.id_class

    JOIN (
        SELECT 
            s2.id_student,
            s2.id_class,
            AVG(j2.grade) AS avg_grade
        FROM Student s2
        JOIN Journal j2 ON s2.id_student = j2.id_student
        GROUP BY s2.id_student, s2.id_class
    ) avg_table 
        ON avg_table.id_student = s.id_student

    JOIN (
        SELECT 
            id_class,
            MAX(avg_grade) AS max_grade
        FROM (
            SELECT 
                s3.id_student,
                s3.id_class,
                AVG(j3.grade) AS avg_grade
            FROM Student s3
            JOIN Journal j3 ON s3.id_student = j3.id_student
            GROUP BY s3.id_student, s3.id_class
        ) t
        GROUP BY id_class
    ) best
        ON best.id_class = c.id_class
       AND best.max_grade = avg_table.avg_grade

    WHERE c.grade BETWEEN p_min_grade AND p_max_grade

    ORDER BY c.grade, c.letter;
END//

DELIMITER ;

CALL GetBestStudentsByClass(1, 7);

CALL GetBestStudentsByClass(6, 4);