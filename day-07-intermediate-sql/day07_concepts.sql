-- Day 7: intermediate PostgreSQL -- standalone revision script.
-- Run in a NEW database named day07_practice, not your existing databases.
-- psql -U postgres -d day07_practice -v ON_ERROR_STOP=1 -f day07_concepts.sql
-- Run once. All names and records are fictional practice data.

-- 1. One-to-many relationship and foreign key
CREATE TABLE departments (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(100)
);
CREATE TABLE employees (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    salary NUMERIC(10,2) NOT NULL CHECK (salary > 0),
    department_id INTEGER REFERENCES departments(id),
    is_active BOOLEAN DEFAULT TRUE,
    phone_number VARCHAR(15),
    manager_id INTEGER REFERENCES employees(id) ON DELETE SET NULL
);
INSERT INTO departments (name, location) VALUES
    ('Engineering', 'Chennai'), ('HR', 'Bangalore'),
    ('Finance', 'Mumbai'), ('Marketing', 'Chennai'),
    ('Research', 'Hyderabad');
INSERT INTO employees (name, salary, department_id, is_active, phone_number) VALUES
    ('Arun', 45000, 1, TRUE, '9000000001'),
    ('Priya', 55000, 2, TRUE, NULL),
    ('Rahul', 35000, 1, FALSE, NULL),
    ('Sneha', 75000, 3, TRUE, NULL),
    ('David', 65000, 1, TRUE, NULL),
    ('Meera', 40000, 4, TRUE, NULL),
    ('Kumar', 85000, 3, TRUE, NULL),
    ('John', 50000, 2, TRUE, NULL),
    ('Anjali', 70000, NULL, NULL, NULL);
UPDATE employees SET manager_id = 5 WHERE id IN (1,3);
UPDATE employees SET manager_id = 7 WHERE id = 4;

-- One-to-one: at most one profile for each employee.
CREATE TABLE employee_profiles (
    employee_id INTEGER PRIMARY KEY REFERENCES employees(id) ON DELETE CASCADE,
    bio TEXT
);
-- Many-to-many: employees and projects through a junction table.
CREATE TABLE projects (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE employee_projects (
    employee_id INTEGER REFERENCES employees(id),
    project_id INTEGER REFERENCES projects(id),
    PRIMARY KEY (employee_id, project_id)
);
INSERT INTO projects VALUES (1, 'Backend API'), (2, 'RAG Assistant');
INSERT INTO employee_projects VALUES (1,1), (1,2), (5,2);

-- 2. Aggregate functions
SELECT COUNT(*) AS total_employees, COUNT(phone_number) AS with_phone,
       COUNT(DISTINCT department_id) AS assigned_departments,
       SUM(salary) AS total_salary, ROUND(AVG(salary),2) AS average_salary,
       MIN(salary) AS lowest_salary, MAX(salary) AS highest_salary,
       MAX(salary) - MIN(salary) AS salary_range
FROM employees;
SELECT SUM(salary) FROM employees WHERE is_active;
SELECT AVG(salary) FROM employees WHERE department_id = 1;

-- 3. GROUP BY and HAVING
SELECT department_id, COUNT(*) AS employee_count,
       SUM(salary) AS total_salary, ROUND(AVG(salary),2) AS avg_salary,
       MIN(salary), MAX(salary)
FROM employees GROUP BY department_id;

SELECT department_id, is_active, COUNT(*)
FROM employees GROUP BY department_id, is_active;

SELECT department_id, SUM(salary) AS total_salary
FROM employees WHERE department_id IS NOT NULL
GROUP BY department_id ORDER BY total_salary DESC LIMIT 1;

SELECT department_id, COUNT(*) AS employee_count
FROM employees GROUP BY department_id HAVING COUNT(*) >= 2;

SELECT department_id, SUM(salary) AS total_salary
FROM employees GROUP BY department_id
HAVING SUM(salary) > 80000 ORDER BY total_salary DESC;

SELECT department_id, COUNT(*), AVG(salary)
FROM employees GROUP BY department_id
HAVING COUNT(*) >= 2 AND AVG(salary) > 50000;

SELECT department_id, COUNT(*)
FROM employees WHERE salary > 45000
GROUP BY department_id HAVING COUNT(*) >= 2;

-- COUNT(is_active) counts TRUE and FALSE, not just TRUE.
SELECT department_id, COUNT(*) AS total,
       COUNT(*) FILTER (WHERE is_active) AS active,
       COUNT(*) FILTER (WHERE NOT is_active) AS inactive
FROM employees GROUP BY department_id;

-- 4. JOINs
SELECT e.name AS employee, d.name AS department, e.salary, d.location
FROM employees e INNER JOIN departments d ON e.department_id = d.id;

SELECT e.name AS employee, d.name AS department
FROM employees e LEFT JOIN departments d ON e.department_id = d.id;

SELECT e.name AS employee, d.name AS department
FROM employees e RIGHT JOIN departments d ON e.department_id = d.id;

SELECT e.name AS employee, d.name AS department
FROM employees e FULL OUTER JOIN departments d ON e.department_id = d.id;

SELECT e.name AS employee, d.name AS possible_department
FROM employees e CROSS JOIN departments d;

-- SELF JOIN: employee and manager from the same table.
SELECT e.name AS employee, m.name AS manager
FROM employees e LEFT JOIN employees m ON e.manager_id = m.id;

-- Many-to-many JOIN through junction table.
SELECT e.name AS employee, p.name AS project
FROM employees e JOIN employee_projects ep ON ep.employee_id = e.id
JOIN projects p ON p.id = ep.project_id;

-- JOIN with WHERE, GROUP BY, HAVING, ORDER BY.
SELECT e.name, e.salary, d.location
FROM employees e JOIN departments d ON e.department_id = d.id
WHERE d.location = 'Chennai' AND e.salary > 40000;

-- COUNT(e.id), not COUNT(*), returns zero for an unmatched department.
SELECT d.name, COUNT(e.id) AS employee_count,
       COALESCE(SUM(e.salary),0) AS total_salary
FROM departments d LEFT JOIN employees e ON d.id = e.department_id
GROUP BY d.id, d.name ORDER BY d.id;

SELECT d.name, SUM(e.salary) AS total_salary
FROM employees e JOIN departments d ON e.department_id = d.id
GROUP BY d.id, d.name HAVING SUM(e.salary) > 100000
ORDER BY total_salary DESC;

-- ON preserves departments with no qualifying employees.
SELECT d.name, e.name FROM departments d
LEFT JOIN employees e ON d.id = e.department_id AND e.salary > 50000;

-- 5. Subqueries
-- Scalar: above company average, minimum, maximum (including ties).
SELECT name, salary FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);
SELECT name, salary FROM employees WHERE salary = (SELECT MIN(salary) FROM employees);
SELECT name, salary FROM employees WHERE salary = (SELECT MAX(salary) FROM employees);

-- Multi-row IN.
SELECT name, salary FROM employees WHERE department_id IN (
    SELECT id FROM departments WHERE location = 'Chennai'
);

-- EXISTS and NOT EXISTS.
SELECT d.name FROM departments d WHERE EXISTS (
    SELECT 1 FROM employees e WHERE e.department_id = d.id
);
SELECT d.name FROM departments d WHERE NOT EXISTS (
    SELECT 1 FROM employees e WHERE e.department_id = d.id
);

-- Correlated: compare with average of own department.
SELECT e.name, e.salary FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary) FROM employees e2 WHERE e2.department_id = e.department_id
);

-- Derived table (subquery in FROM).
SELECT MAX(dept_avg) FROM (
    SELECT department_id, AVG(salary) AS dept_avg FROM employees
    WHERE department_id IS NOT NULL GROUP BY department_id
) AS department_averages;

-- Second distinct highest salary; all tied employees at that salary.
SELECT name, salary FROM employees WHERE salary = (
    SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees)
);

SELECT d.name, SUM(e.salary) AS total_salary
FROM employees e JOIN departments d ON e.department_id = d.id
GROUP BY d.id, d.name
HAVING SUM(e.salary) > 2 * (SELECT AVG(salary) FROM employees);

-- 6. CTE practice: the three requested solutions.
WITH high_salary AS (
    SELECT name, salary FROM employees
    WHERE salary > (SELECT AVG(salary) FROM employees)
)
SELECT * FROM high_salary;

WITH department_totals AS (
    SELECT department_id, SUM(salary) AS total_salary FROM employees
    WHERE department_id IS NOT NULL GROUP BY department_id
)
SELECT d.name, dt.total_salary FROM department_totals dt
JOIN departments d ON dt.department_id = d.id
ORDER BY dt.total_salary DESC, d.id LIMIT 1;

WITH department_counts AS (
    SELECT department_id, COUNT(*) AS employee_count FROM employees GROUP BY department_id
)
SELECT d.name, COALESCE(dc.employee_count,0) AS employee_count
FROM departments d LEFT JOIN department_counts dc ON d.id = dc.department_id
ORDER BY d.id;

-- Multiple CTEs.
WITH high_salary AS (
    SELECT * FROM employees WHERE salary > 50000
), department_count AS (
    SELECT department_id, COUNT(*) AS total FROM high_salary GROUP BY department_id
)
SELECT d.name, dc.total FROM department_count dc
JOIN departments d ON dc.department_id = d.id;

-- Recursive CTE: anchor, recursive step, termination condition.
WITH RECURSIVE numbers AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM numbers WHERE n < 5
)
SELECT n FROM numbers ORDER BY n;

-- Foreign-key violation example (intentionally commented out):
-- INSERT INTO employees (name,salary,department_id) VALUES ('Test',40000,10);
