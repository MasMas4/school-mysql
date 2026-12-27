DROP PROCEDURE IF EXISTS GetClassAverageGrades;

DELIMITER //

CREATE PROCEDURE GetClassAverageGrades(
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
        ROUND(AVG(j.grade), 2) AS avg_class_grade
    FROM Class c
    JOIN Student s ON c.id_class = s.id_class
    JOIN Journal j ON s.id_student = j.id_student
    WHERE c.grade BETWEEN p_min_grade AND p_max_grade
    GROUP BY c.id_class
    ORDER BY avg_class_grade DESC;
END//

DELIMITER ;

CALL GetClassAverageGrades(1, 7);

CALL GetClassAverageGrades(6, 4);