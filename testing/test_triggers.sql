-- Позитивные и негативные тестовые запросы для проверки 5 триггеров из sql/03_triggers.sql
-- Выполняйте запросы по одному: некорректные записи должны отклоняться с SQLSTATE '45000'.
USE school;

INSERT INTO Teacher 
(last_name, first_name, middle_name, passport_data, start_date, school_join_date, birth_date)
VALUES
('Иванов', 'Иван', 'Иванович', '1234 567890', '2020-09-01', '2020-09-01', '1980-05-10');

INSERT INTO Teacher 
(last_name, first_name, middle_name, passport_data, start_date, school_join_date, birth_date)
VALUES
('Петров', 'Пётр', 'Петрович', '9876 543210', '2024-09-01', '2024-09-01', '2015-01-01');

INSERT INTO Class
(grade, letter, id_teacher)
VALUES
(5, 'A', NULL);

INSERT INTO Class
(grade, letter, id_teacher)
VALUES
(9, 'Z', NULL);

INSERT INTO Student
(last_name, first_name, middle_name, birth_date, address, enrollment_date, phone, id_class)
VALUES
('Сидоров', 'Сидор', 'Сидорович', '2015-03-01', 'Москва', '2022-09-01', '123456789', 1);

INSERT INTO Student
(last_name, first_name, middle_name, birth_date, address, enrollment_date, phone, id_class)
VALUES
('Кузнецов', 'Иван', 'Иванович', '2015-03-01', 'Москва', '2010-09-01', '987654321', 1);

INSERT INTO Journal
(id_student, id_teacher, id_subject, grade, grade_date)
VALUES
(1, 1, 1, 5, '2026-05-01');

INSERT INTO Journal
(id_student, id_teacher, id_subject, grade, grade_date)
VALUES
(1, 1, 1, 10, '2026-05-01');

INSERT INTO Teaching_Load
(id_teacher, id_class, id_subject, hours_per_week, academic_year)
VALUES
(1, 1, 1, 18, '2025-2026');

INSERT INTO Teaching_Load
(id_teacher, id_class, id_subject, hours_per_week, academic_year)
VALUES
(1, 1, 1, 50, '2025-2026');
