-- Создание ролей (учётных записей MySQL) и разграничение прав доступа к БД school
-- Перед выполнением замените плейсхолдеры CHANGE_ME_* на надёжные пароли.

DROP USER IF EXISTS 'administrator'@'localhost';
DROP USER IF EXISTS 'director'@'localhost';
DROP USER IF EXISTS 'zavuch'@'localhost';
DROP USER IF EXISTS 'economist'@'localhost';

CREATE USER 'administrator'@'localhost' IDENTIFIED BY 'CHANGE_ME_ADMIN_PASSWORD';
CREATE USER 'director'@'localhost' IDENTIFIED BY 'CHANGE_ME_DIRECTOR_PASSWORD';
CREATE USER 'zavuch'@'localhost' IDENTIFIED BY 'CHANGE_ME_ZAVUCH_PASSWORD';
CREATE USER 'economist'@'localhost' IDENTIFIED BY 'CHANGE_ME_ECONOMIST_PASSWORD';


GRANT ALL PRIVILEGES ON school.* TO 'administrator'@'localhost';

GRANT SELECT ON school.* TO 'director'@'localhost';

GRANT SELECT, INSERT, UPDATE ON school.teacher TO 'zavuch'@'localhost';

GRANT SELECT, INSERT, UPDATE, DELETE ON school.teaching_load TO 'economist'@'localhost';

-- Только просмотр на остальные таблицы
GRANT SELECT ON school.class TO 'economist'@'localhost';
GRANT SELECT ON school.subject TO 'economist'@'localhost';
GRANT SELECT ON school.teacher TO 'economist'@'localhost';
FLUSH PRIVILEGES;
