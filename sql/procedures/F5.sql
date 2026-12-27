DROP PROCEDURE IF EXISTS GetGenderPercentByGrade;

DELIMITER //

CREATE PROCEDURE GetGenderPercentByGrade(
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
        ROUND(SUM(CASE WHEN s.gender = 'M' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS percent_boys,
        ROUND(SUM(CASE WHEN s.gender = 'F' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS percent_girls
    FROM Student s
    JOIN Class c ON s.id_class = c.id_class
    WHERE c.grade BETWEEN p_min_grade AND p_max_grade
    GROUP BY c.grade;
END//

DELIMITER ;

CALL GetGenderPercentByGrade(1, 7);

CALL GetGenderPercentByGrade(6, 4);