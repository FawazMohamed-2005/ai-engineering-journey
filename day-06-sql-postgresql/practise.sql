- Day 6: PostgreSQL fundamentals and employee management
-- Run in a dedicated practice database, NOT your existing college_db/company_db.
-- In psql, first run: CREATE DATABASE day06_practice;
-- Then: \c day06_practice
-- Run this file once in the fresh database using \i 'C:/path/day06_practice.sql'
-- All names and emails below are fictional practice data.

-- 1. DDL and constraints
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    age SMALLINT CHECK (age BETWEEN 17 AND 35),
    department VARCHAR(50) NOT NULL,
    cgpa NUMERIC(4,2) DEFAULT 0.00 CHECK (cgpa BETWEEN 0 AND 10),
    date_of_birth DATE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- 2. ALTER TABLE
ALTER TABLE students ADD COLUMN phone VARCHAR(15);
ALTER TABLE students RENAME COLUMN phone TO mobile_number;
ALTER TABLE students ALTER COLUMN name TYPE VARCHAR(200);
ALTER TABLE students ALTER COLUMN name SET NOT NULL;
ALTER TABLE students ALTER COLUMN cgpa SET DEFAULT 0.00;
ALTER TABLE students ADD COLUMN address TEXT;
ALTER TABLE students DROP COLUMN address;
ALTER TABLE students ADD CONSTRAINT valid_department CHECK (department <> '');
ALTER TABLE students DROP CONSTRAINT valid_department;

-- 3. INSERT (single, multiple, defaults and RETURNING)
INSERT INTO students (id, name, email, age, department, cgpa)
VALUES (101, 'Arun', 'arun@example.com', 21, 'CSE', 8.50)
RETURNING id, name;
INSERT INTO students (id, name, email, age, department, cgpa) VALUES
(102, 'Priya', 'priya@example.com', 22, 'ECE', 9.20),
(103, 'Rahul', 'rahul@example.com', 20, 'CSE', 7.80),
(104, 'David', 'david@example.com', 21, 'IT', 8.90),
(105, 'Kumar', 'kumar@example.com', 23, 'MECH', 6.50),
(106, 'Sneha', 'sneha@example.com', 20, 'CSE', 9.50),
(107, 'John', 'john@example.com', 22, 'IT', 7.20),
(108, 'Meera', 'meera@example.com', 21, 'ECE', 8.70);
INSERT INTO students (id, name, department, cgpa)
VALUES (109, 'Demo', 'IT', DEFAULT);
DELETE FROM students WHERE id = 109;

-- 4. UPDATE and DELETE
UPDATE students SET cgpa = 9.00 WHERE id = 101;
UPDATE students SET department = 'CSE' WHERE id = 105;
UPDATE students SET cgpa = cgpa + 0.50 WHERE id = 103;
UPDATE students SET is_active = TRUE WHERE department = 'CSE';
UPDATE students SET mobile_number = '9000000001' WHERE id = 102 RETURNING *;
DELETE FROM students WHERE id = 107;
DELETE FROM students WHERE cgpa < 7.00 RETURNING *;

-- 5. SELECT, aliases, DISTINCT, calculated values and NULL
SELECT * FROM students;
SELECT name, cgpa FROM students;
SELECT name AS student_name, cgpa AS grade FROM students;
SELECT DISTINCT department FROM students;
SELECT DISTINCT department, age FROM students;
SELECT name, cgpa * 10 AS arithmetic_example FROM students;
SELECT * FROM students WHERE cgpa >= 9;
SELECT * FROM students WHERE department <> 'CSE';
SELECT * FROM students WHERE mobile_number IS NULL;
SELECT * FROM students WHERE mobile_number IS NOT NULL;
SELECT name, COALESCE(mobile_number, 'Not provided') AS mobile FROM students;

-- 6. Operators
SELECT * FROM students WHERE department = 'CSE' AND cgpa > 8.50;
SELECT * FROM students WHERE department = 'CSE' OR department = 'IT';
SELECT * FROM students WHERE NOT department = 'CSE';
SELECT * FROM students WHERE (department = 'CSE' OR department = 'ECE') AND cgpa >= 9;
SELECT * FROM students WHERE department IN ('CSE', 'IT');
SELECT * FROM students WHERE department NOT IN ('CSE', 'ECE');
SELECT * FROM students WHERE cgpa BETWEEN 8.50 AND 9.20;
SELECT * FROM students WHERE cgpa NOT BETWEEN 8.50 AND 9.20;
SELECT * FROM students WHERE name LIKE 'A%';
SELECT * FROM students WHERE name LIKE '%a';
SELECT * FROM students WHERE name LIKE '_____';
SELECT * FROM students WHERE name LIKE '_r%';
SELECT * FROM students WHERE name ILIKE '%r%';
SELECT * FROM students WHERE is_active;
SELECT * FROM students WHERE NOT is_active;
SELECT * FROM students WHERE is_active IS NULL;

-- 7. Sorting and pagination
SELECT * FROM students ORDER BY name ASC;
SELECT * FROM students ORDER BY cgpa DESC NULLS LAST, id ASC;
SELECT * FROM students ORDER BY age ASC, cgpa DESC, id ASC;
SELECT * FROM students ORDER BY cgpa DESC NULLS LAST, id ASC LIMIT 3;
SELECT * FROM students ORDER BY cgpa ASC NULLS LAST, id ASC LIMIT 2;
SELECT * FROM students ORDER BY cgpa DESC NULLS LAST, id ASC LIMIT 1 OFFSET 1;
SELECT * FROM students WHERE department = 'CSE' ORDER BY cgpa DESC NULLS LAST, id ASC LIMIT 1;
SELECT * FROM students ORDER BY id ASC LIMIT 3 OFFSET 3;
SELECT * FROM students ORDER BY mobile_number ASC NULLS LAST, id ASC;
SELECT * FROM students ORDER BY mobile_number ASC NULLS FIRST, id ASC;

-- 8. Safe demonstration of DELETE, TRUNCATE, DROP on a temporary table
CREATE TEMP TABLE ddl_demo (id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY);
INSERT INTO ddl_demo DEFAULT VALUES;
DELETE FROM ddl_demo WHERE id = 1;
TRUNCATE TABLE ddl_demo RESTART IDENTITY;
DROP TABLE ddl_demo;

-- 9. Foreign key introduction (joins covered on Day 7)
CREATE TABLE departments (id INTEGER PRIMARY KEY, name VARCHAR(50) NOT NULL UNIQUE);
CREATE TABLE department_members (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department_id INTEGER REFERENCES departments(id)
);
INSERT INTO departments VALUES (1, 'CSE'), (2, 'ECE');
INSERT INTO department_members (name, department_id) VALUES ('Arun', 1);

-- 10. Employee management mini-project
CREATE TABLE employees (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    age SMALLINT CHECK (age BETWEEN 18 AND 65),
    department VARCHAR(50) NOT NULL,
    salary NUMERIC(10,2) NOT NULL CHECK (salary > 0),
    joining_date DATE DEFAULT CURRENT_DATE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO employees (name, email, age, department, salary) VALUES
('Arun', 'arun@example.com', 24, 'Engineering', 45000),
('Priya', 'priya@example.com', 28, 'HR', 55000),
('Rahul', 'rahul@example.com', 23, 'Engineering', 35000),
('Sneha', 'sneha@example.com', 30, 'Finance', 75000),
('David', 'david@example.com', 26, 'Engineering', 65000),
('Meera', 'meera@example.com', 25, 'Marketing', 40000),
('Kumar', 'kumar@example.com', 32, 'Finance', 85000),
('John', 'john@example.com', 29, 'HR', 50000),
('Anjali', 'anjali@example.com', 27, 'Engineering', 70000),
('Ravi', 'ravi@example.com', 22, 'Marketing', 30000);

-- Final assessment queries (in exercise order)
SELECT * FROM employees WHERE is_active;
SELECT name AS employee_name, salary AS monthly_salary FROM employees;
SELECT * FROM employees WHERE salary BETWEEN 40000 AND 70000;
SELECT * FROM employees WHERE department IN ('Engineering', 'Finance');
SELECT * FROM employees WHERE name ILIKE '%a%';
SELECT DISTINCT department FROM employees;
SELECT * FROM employees ORDER BY salary DESC, id ASC LIMIT 3;
SELECT * FROM employees ORDER BY salary DESC, id ASC LIMIT 1 OFFSET 1;
SELECT * FROM employees ORDER BY department ASC, salary DESC, id ASC;
SELECT * FROM employees ORDER BY id ASC LIMIT 3 OFFSET 6;
UPDATE employees SET salary = salary * 1.10 WHERE department = 'Engineering';
UPDATE employees SET is_active = FALSE WHERE salary < 40000;
ALTER TABLE employees ADD COLUMN phone_number VARCHAR(15) UNIQUE;
UPDATE employees SET phone_number = '9000000001' WHERE email = 'arun@example.com' RETURNING *;
DELETE FROM employees WHERE is_active = FALSE RETURNING *;
SELECT * FROM employees ORDER BY id; -- 8 employees remain

-- Constraint tests: intentionally invalid; uncomment and run individually.
-- INSERT INTO employees (name,email,age,department,salary) VALUES ('Test','arun@example.com',25,'HR',40000);
-- INSERT INTO employees (name,email,age,department,salary) VALUES ('Test','test@example.com',15,'HR',40000);
-- INSERT INTO employees (name,email,age,department,salary) VALUES ('Test','test@example.com',25,'HR',-1);
-- INSERT INTO employees (name,email,age,department,salary) VALUES (NULL,'test@example.com',25,'HR',40000);
-- Valid defaults demonstration (rolled back; identity sequence can still advance).
BEGIN;
INSERT INTO employees (name,email,age,department,salary)
VALUES ('Test','test@example.com',25,'HR',40000)
RETURNING id, joining_date, is_active, created_at;
ROLLBACK;