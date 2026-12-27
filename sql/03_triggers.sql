-- Триггеры проверки целостности данных для БД school (MySQL)
USE school;

DROP TRIGGER IF EXISTS trg_teacher_birth_date_check;
DROP TRIGGER IF EXISTS trg_class_grade_check;
DROP TRIGGER IF EXISTS trg_student_enrollment_check;
DROP TRIGGER IF EXISTS trg_journal_grade_check;
DROP TRIGGER IF EXISTS trg_journal_auto_date;

DELIMITER //

CREATE TRIGGER trg_teacher_birth_date_check
BEFORE INSERT ON Teacher
FOR EACH ROW
BEGIN
    IF NEW.birth_date > CURDATE() THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: teacher birth date cannot be in the future';
    END IF;

    IF TIMESTAMPDIFF(YEAR, NEW.birth_date, CURDATE()) < 18 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: teacher must be at least 18 years old';
    END IF;
END//

CREATE TRIGGER trg_class_grade_check
BEFORE INSERT ON Class
FOR EACH ROW
BEGIN
    IF NEW.grade NOT BETWEEN 1 AND 7 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: class grade must be between 1 and 7';
    END IF;

    IF NEW.letter NOT IN ('A', 'B', 'C') THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: invalid class letter';
    END IF;
END//

CREATE TRIGGER trg_student_enrollment_check
BEFORE INSERT ON Student
FOR EACH ROW
BEGIN
    IF NEW.enrollment_date < NEW.birth_date THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: enrollment date cannot be earlier than birth date';
    END IF;
END//

CREATE TRIGGER trg_journal_grade_check
BEFORE INSERT ON Journal
FOR EACH ROW
BEGIN
    IF NEW.grade NOT BETWEEN 1 AND 5 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: grade must be between 1 and 5';
    END IF;
END//

CREATE TRIGGER trg_teaching_load_hours_check
BEFORE INSERT ON Teaching_Load
FOR EACH ROW
BEGIN
    IF NEW.hours_per_week <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: hours per week must be greater than 0';
    END IF;

    IF NEW.hours_per_week > 40 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'ERROR: hours per week cannot exceed 40';
    END IF;
END//

DELIMITER ;
