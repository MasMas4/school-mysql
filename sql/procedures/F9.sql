DROP PROCEDURE IF EXISTS GetTeacherJournalStats;

DELIMITER //

CREATE PROCEDURE GetTeacherJournalStats(
    IN p_min_count INT,
    IN p_max_count INT
)
BEGIN
    IF p_min_count IS NULL OR p_max_count IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: count bounds cannot be NULL';
    END IF;

    IF p_min_count < 0 OR p_max_count < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: count cannot be negative';
    END IF;

    IF p_min_count > p_max_count THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: min count cannot be greater than max count';
    END IF;

    SELECT 
        t.last_name,
        t.first_name,
        t.middle_name,
        COUNT(j.id_journal) AS total_grades_given
    FROM Teacher t
    JOIN Journal j ON t.id_teacher = j.id_teacher
    GROUP BY t.id_teacher
    HAVING COUNT(j.id_journal) BETWEEN p_min_count AND p_max_count
    ORDER BY total_grades_given DESC;
END//

DELIMITER ;

CALL GetTeacherJournalStats(0, 100);

CALL GetTeacherJournalStats(10, 5);