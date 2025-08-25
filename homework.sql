-- 📄 Примеры команд SQL (подсказки):
-- ===========================
-- Как создать таблицу:
-- CREATE TABLE table_name (
--     column1 datatype,
--     column2 datatype,
--     ...
-- );

-- Как вставить данные:
-- INSERT INTO table_name (column1, column2) VALUES ('value1', 'value2');

-- Как обновить данные:
-- UPDATE table_name SET column1 = 'new_value' WHERE some_condition;

-- Как добавить новый столбец:
-- ALTER TABLE table_name ADD COLUMN column_name datatype;

-- Как удалить таблицу:
-- DROP TABLE table_name;

-- ===========================
-- 📋 Задания (выполняйте TODO):
-- ===========================


-- ✅ TODO 1: Создайте таблицу "Employees" с полями:
-- Name (TEXT), Position (TEXT), Department (TEXT), Salary (NUMERIC)

CREATE TABLE Employees (
    Name TEXT,
    Position TEXT,
    Department TEXT,
    Salary NUMERIC
);


-- ✅ TODO 2: Вставьте несколько записей в таблицу "Employees"

INSERT INTO Employees (Name) VALUES ('Мики'), ('Съюзен'), ('Стив'), ('Джек'), ('Джим');


-- ✅ TODO 3: Измените должность одного из сотрудников на более высокую

UPDATE Employees SET Position = 'Разработчик' WHERE Name = 'Мики';
UPDATE Employees SET Position = 'Manager' WHERE Name = 'Съюзен';


-- ✅ TODO 4: Добавьте новое поле "HireDate" (DATE) в таблицу "Employees"

ALTER TABLE Employees ADD COLUMN HireDate DATE;


-- ✅ TODO 5: Добавьте дату приема на работу для всех сотрудников

UPDATE Employees SET HireDate = '2025-12-13' WHERE Name IN ('Мики', 'Съюзен', 'Стив', 'Джек', 'Джим');


-- ✅ TODO 6: Найдите всех сотрудников с должностью "Manager"

SELECT * FROM Employees WHERE Position = 'Manager';


-- ✅ TODO 7: Найдите всех сотрудников с зарплатой больше 5000

UPDATE Employees SET salary = 3000 WHERE name IN ('Мики', 'Съюзен');
UPDATE Employees SET salary = 5000 WHERE name = 'Джек';
UPDATE Employees SET salary = 9000 WHERE name IN ('Стив', 'Джим');

SELECT * FROM Employees WHERE Salary > 5000;


-- ✅ TODO 8: Найдите всех сотрудников, которые работают в отделе "Sales"

UPDATE Employees SET Department = 'Sales' WHERE NAME = 'Стив';

SELECT * FROM Employees WHERE Department = 'Sales';


-- ✅ TODO 9: Найдите среднюю зарплату всех сотрудников

SELECT AVG(Salary) FROM Employees;


-- ✅ TODO 10: Удалите таблицу "Employees"

-- ⚠️ ВНИМАНИЕ: Эта команда удалит таблицу и все данные!
-- Выполняйте её только после того, как закончите все задания выше.

DROP TABLE Employees;


-- 🎯 *Задание с повышенным уровнем сложности:*
-- Реализуйте задачи 6–9 в виде ХРАНИМЫХ ФУНКЦИЙ или ПРОЦЕДУР.

-- Подсказка:
-- CREATE FUNCTION или CREATE PROCEDURE
-- BEGIN ... END

-- Пример вызова:
-- CALL имя_процедуры();


-- ✅ TODO 6: Найдите всех сотрудников с должностью "Manager"
CREATE FUNCTION get_employees_by_position()
RETURNS SETOF Employees
AS $$
BEGIN
    RETURN QUERY
    SELECT * FROM Employees WHERE Position = 'Manager';
END;
$$ LANGUAGE plpgsql STABLE;

SELECT * FROM get_employees_by_position();


-- ✅ TODO 7: Найдите всех сотрудников с зарплатой больше 5000
CREATE FUNCTION big_salary()
RETURNS SETOF Employees
AS $$
BEGIN
    RETURN QUERY
    SELECT * FROM Employees WHERE Salary > 5000;
END;
$$ LANGUAGE plpgsql STABLE;

SELECT * FROM big_salary()


-- ✅ TODO 8: Найдите всех сотрудников, которые работают в отделе "Sales"
CREATE FUNCTION user_dep()
RETURNS SETOF Employees
AS $$
BEGIN
    RETURN QUERY
    SELECT * FROM Employees WHERE Department = 'Sales';
END;
$$ LANGUAGE plpgsql STABLE;

SELECT * FROM user_dep()


-- ✅ TODO 9: Найдите среднюю зарплату всех сотрудников
CREATE FUNCTION get_averange_salary()
RETURNS NUMERIC
AS $$
DECLARE
    avg_salary NUMERIC;
BEGIN
    SELECT AVG(Salary) INTO avg_salary FROM Employees;
    RETURN avg_salary;
END;
$$ LANGUAGE plpgsql;

SELECT * FROM get_averange_salary();
