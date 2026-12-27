SELECT 
    last_name,
    first_name,
    middle_name,
    enrollment_date
FROM Student
WHERE enrollment_date <= DATE_SUB('2026-05-01', INTERVAL 5 YEAR);