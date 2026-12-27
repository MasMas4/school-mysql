# Тестирование триггеров целостности и ролевой модели (MySQL)

В этом файле собраны проверки, заложенные в SQL-скриптах [`sql/03_triggers.sql`](../sql/03_triggers.sql) и [`sql/04_roles.sql`](../sql/04_roles.sql). Сами тестовые SQL-запросы вынесены в [`testing/test_triggers.sql`](test_triggers.sql).

---

## 1. Тест-кейсы для триггеров целостности (`TRIGGERS`)

| ID | Триггер | Тип | Входные данные | Ожидаемый результат |
|---|---|---|---|---|
| TC-01 | `trg_teacher_birth_date_check` | Позитивный | Учитель с датой рождения `1980-05-10` (старше 18 лет) | Запись успешно добавляется в `Teacher` |
| TC-02 | `trg_teacher_birth_date_check` | Негативный | Учитель с датой рождения `2015-01-01` (младше 18 лет) | Ошибка `SQLSTATE '45000'`: `ERROR: teacher must be at least 18 years old` |
| TC-03 | `trg_class_grade_check` | Позитивный | Класс `(5, 'A')` | Запись успешно добавляется в `Class` |
| TC-04 | `trg_class_grade_check` | Негативный | Класс `(9, 'Z')` (номер вне 1–7, буква не в A/B/C) | Ошибка `SQLSTATE '45000'`: `ERROR: class grade must be between 1 and 7` |
| TC-05 | `trg_student_enrollment_check` | Позитивный | Ученик: рождение `2015-03-01`, зачисление `2022-09-01` | Запись успешно добавляется в `Student` |
| TC-06 | `trg_student_enrollment_check` | Негативный | Ученик: рождение `2015-03-01`, зачисление `2010-09-01` (раньше рождения) | Ошибка `SQLSTATE '45000'`: `ERROR: enrollment date cannot be earlier than birth date` |
| TC-07 | `trg_journal_grade_check` | Позитивный | Оценка `5` в `Journal` | Запись успешно добавляется в `Journal` |
| TC-08 | `trg_journal_grade_check` | Негативный | Оценка `10` в `Journal` (вне диапазона 1–5) | Ошибка `SQLSTATE '45000'`: `ERROR: grade must be between 1 and 5` |
| TC-09 | `trg_teaching_load_hours_check` | Позитивный | Нагрузка `18` часов в неделю | Запись успешно добавляется в `Teaching_Load` |
| TC-10 | `trg_teaching_load_hours_check` | Негативный | Нагрузка `50` часов в неделю (превышает 40) | Ошибка `SQLSTATE '45000'`: `ERROR: hours per week cannot exceed 40` |

---

## 2. Матрица прав доступа по ролям (`sql/04_roles.sql`)

| Роль (пользователь MySQL) | Разрешённые операции в БД `school` |
|---|---|
| `administrator` | Полный доступ (`ALL PRIVILEGES`) ко всем таблицам БД `school` |
| `director` | Только чтение (`SELECT`) всех таблиц БД `school` |
| `zavuch` | Чтение, добавление и обновление (`SELECT, INSERT, UPDATE`) в таблице `school.teacher` |
| `economist` | Полный CRUD (`SELECT, INSERT, UPDATE, DELETE`) в `school.teaching_load`; только чтение (`SELECT`) в `class`, `subject`, `teacher` |
