# Day 07 — Intermediate SQL (PostgreSQL)

Part of my AI Engineering Journey. This day builds on Day 6 (SQL fundamentals) and prepares me for relational database work in backend and AI applications.

## Topics covered

- Aggregate functions, GROUP BY, HAVING
- Table relationships and foreign keys
- INNER, LEFT, RIGHT, FULL OUTER, CROSS and SELF JOIN
- Subqueries (including correlated queries)
- Common Table Expressions (CTEs)

## Running the practice file

The accompanying `day07_concepts.sql` creates its own example tables and fictional data. It is independent of the existing Day 6 database.

In PowerShell, from this folder (assuming psql is on PATH):

```powershell
psql -U postgres -d postgres -c "CREATE DATABASE day07_practice;"
psql -U postgres -d day07_practice -v ON_ERROR_STOP=1 -f day07_concepts.sql
```

Run the script once in a fresh database. Do not run it in an existing company database or a database containing important data.

## 1. Aggregate functions

Aggregate functions summarize multiple rows to produce a value.

| Function | Purpose |
| --- | --- |
| COUNT(*) | Count all rows |
| COUNT(column) | Count non-NULL values |
| COUNT(DISTINCT column) | Count distinct non-NULL values |
| SUM(column) | Calculate total |
| AVG(column) | Calculate average |
| MIN(column) | Find minimum |
| MAX(column) | Find maximum |
| ROUND(value, 2) | Round numeric value to two decimal places |

```sql
SELECT COUNT(*) AS total_employees,
       SUM(salary) AS total_salary,
       ROUND(AVG(salary), 2) AS average_salary
FROM employees;
```

Use cases: payroll totals, revenue calculation, order counts, dashboard statistics.

**NULL and boolean values:** COUNT(is_active) counts both TRUE and FALSE, as long as they are not NULL. To count only active employees:

```sql
SELECT COUNT(*) FILTER (WHERE is_active) AS active_count
FROM employees;
```

SUM and AVG ignore NULL values. COUNT returns 0 on an empty input; SUM, AVG, MIN and MAX return NULL instead.

## 2. GROUP BY

Groups rows with matching values so aggregates can be calculated for each group.

```sql
SELECT department_id, COUNT(*) AS employee_count,
       SUM(salary) AS total_salary
FROM employees
GROUP BY department_id
ORDER BY total_salary DESC;
```

As a general rule, selected columns must either be grouped or aggregated (PostgreSQL also permits some functionally dependent columns).

Multiple columns can be grouped together:

```sql
SELECT department_id, is_active, COUNT(*)
FROM employees
GROUP BY department_id, is_active;
```

Use cases: salary by department, revenue by month, orders by status.

## 3. WHERE vs HAVING

| WHERE | HAVING |
| --- | --- |
| Filters individual rows before grouping | Filters groups after grouping |
| Can filter salary > 45000 | Can filter SUM(salary) > 100000 |
| Cannot directly use aggregate functions at the same query level | Can use aggregate functions |

```sql
SELECT department_id, COUNT(*) AS employee_count
FROM employees
WHERE salary > 45000
GROUP BY department_id
HAVING COUNT(*) >= 2;
```

Typical logical query processing order:

```text
FROM / JOIN / ON
WHERE
GROUP BY
HAVING
SELECT
DISTINCT
ORDER BY
LIMIT / OFFSET
```

This is a conceptual order, not necessarily the physical execution plan.

## 4. Table relationships

**One-to-one (1:1):** an employee can have at most one profile. A unique foreign key or a foreign key that is also a primary key enforces this.

**One-to-many (1:N):** a department can contain many employees. Each employee references at most one department.

**Many-to-many (M:N):** an employee can work on multiple projects, and a project can have multiple employees. A junction table connects the two.

```sql
CREATE TABLE employee_projects (
    employee_id INTEGER REFERENCES employees(id),
    project_id INTEGER REFERENCES projects(id),
    PRIMARY KEY (employee_id, project_id)
);
```

### Foreign keys

```sql
department_id INTEGER REFERENCES departments(id)
```

A foreign key requires a non-NULL referenced value to exist in the parent table. Add NOT NULL if the relationship is mandatory.

Create referenced tables first, then dependent tables. Insert parent rows before child rows.

| ON DELETE option | Behavior |
| --- | --- |
| NO ACTION (default) | Rejects deletion if referencing rows would violate the constraint |
| RESTRICT | Prevents deletion of a referenced row immediately |
| CASCADE | Deletes dependent rows automatically |
| SET NULL | Sets the foreign key to NULL (if allowed) |
| SET DEFAULT | Sets the foreign key to its default (must satisfy constraints) |

Use CASCADE only when dependent records should genuinely disappear with their parent.

## 5. JOINs

JOINs combine rows from related tables. Aliases such as e and d make queries shorter and help distinguish columns with identical names.

```sql
SELECT e.name AS employee, d.name AS department
FROM employees e
INNER JOIN departments d ON e.department_id = d.id;
```

| JOIN | Result |
| --- | --- |
| INNER JOIN | Only matching rows on both sides |
| LEFT JOIN | All left rows, plus matching right rows |
| RIGHT JOIN | All right rows, plus matching left rows |
| FULL OUTER JOIN | All rows from both sides, including unmatched rows |
| CROSS JOIN | Every possible pair of rows |
| SELF JOIN | Joins a table to itself using different aliases |

Unmatched columns in outer joins become NULL.

Using the SQL file's fictional dataset (9 employees, 5 departments, 1 unassigned employee, 1 empty department), the employee-to-department joins return 8 INNER rows, 9 LEFT rows, 9 RIGHT rows, 10 FULL rows and 45 CROSS rows.

### LEFT JOIN with counts

```sql
SELECT d.name, COUNT(e.id) AS employee_count
FROM departments d
LEFT JOIN employees e ON d.id = e.department_id
GROUP BY d.id, d.name;
```

Use COUNT(e.id), not COUNT(*), to return zero for empty departments.

### ON vs WHERE in outer joins

```sql
SELECT d.name, e.name
FROM departments d
LEFT JOIN employees e
    ON d.id = e.department_id AND e.salary > 50000;
```

The ON condition preserves departments with no qualifying employees. Moving the salary filter to WHERE removes their NULL-extended rows.

### SELF JOIN

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id;
```

### Multi-table JOIN

```sql
SELECT e.name, p.name AS project
FROM employees e
JOIN employee_projects ep ON ep.employee_id = e.id
JOIN projects p ON p.id = ep.project_id;
```

Use cases: orders with customers, user roles, products with categories, employees with managers.

## 6. Subqueries

A subquery is a query nested inside another query.

### Scalar subquery

Returns at most one row and one column.

```sql
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

Why not write WHERE salary = MAX(salary)? WHERE filters rows before aggregation at the same query level.

```sql
SELECT name, salary
FROM employees
WHERE salary = (SELECT MAX(salary) FROM employees);
```

This returns all employees tied at the maximum salary.

### IN (multiple matching values)

```sql
SELECT name FROM employees
WHERE department_id IN (
    SELECT id FROM departments WHERE location = 'Chennai'
);
```

### EXISTS and NOT EXISTS

Check whether a matching row exists. NOT EXISTS is especially useful for finding empty departments and avoiding NULL-related NOT IN surprises.

```sql
SELECT d.name FROM departments d
WHERE NOT EXISTS (
    SELECT 1 FROM employees e WHERE e.department_id = d.id
);
```

### Correlated subquery

References a value from the outer query.

```sql
SELECT e.name, e.salary
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department_id = e.department_id
);
```

Use case: find employees earning more than their own department average.

### Subquery in FROM (derived table)

```sql
SELECT MAX(average_salary)
FROM (
    SELECT department_id, AVG(salary) AS average_salary
    FROM employees
    WHERE department_id IS NOT NULL
    GROUP BY department_id
) AS department_averages;
```

### Second distinct highest salary

```sql
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

Returns NULL when no second distinct salary exists. Use another equality subquery if employee names are required.

## 7. Common Table Expressions (CTEs)

A CTE is a named query result defined using WITH, available within the SQL statement that follows it. It helps make complex SQL readable and reusable within that statement. It does not create a permanent table.

General syntax:

```sql
WITH cte_name AS (
    SELECT ...
)
SELECT * FROM cte_name;
```

### Exercise 1 — Above-average employees

```sql
WITH high_salary AS (
    SELECT name, salary FROM employees
    WHERE salary > (SELECT AVG(salary) FROM employees)
)
SELECT * FROM high_salary;
```

### Exercise 2 — Department with the highest total salary

```sql
WITH department_totals AS (
    SELECT department_id, SUM(salary) AS total_salary
    FROM employees
    WHERE department_id IS NOT NULL
    GROUP BY department_id
)
SELECT d.name, dt.total_salary
FROM department_totals dt
JOIN departments d ON dt.department_id = d.id
ORDER BY dt.total_salary DESC, d.id
LIMIT 1;
```

LIMIT 1 returns one department, even if others tie. The additional id sort breaks ties deterministically.

### Exercise 3 — Department names and employee counts

```sql
WITH department_counts AS (
    SELECT department_id, COUNT(*) AS employee_count
    FROM employees
    GROUP BY department_id
)
SELECT d.name, COALESCE(dc.employee_count, 0) AS employee_count
FROM departments d
LEFT JOIN department_counts dc ON d.id = dc.department_id
ORDER BY d.id;
```

COALESCE returns the first non-NULL argument, giving empty departments a count of zero.

### Multiple CTEs

```sql
WITH high_salary AS (
    SELECT * FROM employees WHERE salary > 50000
), department_counts AS (
    SELECT department_id, COUNT(*) AS total
    FROM high_salary
    GROUP BY department_id
)
SELECT * FROM department_counts;
```

### Recursive CTE

```sql
WITH RECURSIVE numbers AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM numbers WHERE n < 5
)
SELECT n FROM numbers ORDER BY n;
```

Use cases: hierarchies, organization charts, nested categories. A recursive CTE needs an initial query and a recursive step that eventually terminates.

### CTE vs subquery

| CTE | Subquery |
| --- | --- |
| Defined using WITH | Written inside another query |
| Named and can be referenced repeatedly in a statement | Often used inline |
| Useful for multiple stages of transformation | Useful for short nested comparisons |

CTEs are not automatically faster than subqueries.

## Expected results for the CTE exercises

For the data supplied in day07_concepts.sql:

- Company average: approximately 57,777.78.
- Above-average employees: Sneha, David, Kumar and Anjali.
- Highest department total: Finance, 160,000.00.
- Department counts: Engineering 3, HR 2, Finance 2, Marketing 1, Research 0.

Your existing practice database may contain different data.

## GitHub workflow

From the repository root, create a feature branch before staging this folder. Ensure no unrelated changes are pending before switching branches.

```bash
git status
git switch main
git pull --ff-only origin main
git switch -c feature/day-07-sql
git add day-07-intermediate-sql/README.md day-07-intermediate-sql/day07_concepts.sql
git status
git commit -m "feat: complete Day 7 intermediate SQL"
git push -u origin feature/day-07-sql
```

Open a pull request into main on GitHub, review the changes, and merge it. Then sync your local main branch:

```bash
git switch main
git pull --ff-only origin main
```

## Project applications

- Generate backend API reports across related tables.
- Calculate analytical metrics with aggregates and CTEs.
- Model relational data for users, projects and documents.
- Retrieve and filter records while preserving relationships.

Next: database normalization, indexes, query plans, and transactions.
