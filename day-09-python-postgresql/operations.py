from database import get_connection


def add_employee(
    name: str,
    email: str,
    department: str,
    salary: float
) -> int:
    """Insert an employee and return the generated ID."""

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO employees
                (name, email, department, salary)
                VALUES (%s, %s, %s, %s)
                RETURNING id
                """,
                (name, email, department, salary)
            )
            employee_id = cursor.fetchone()[0]

    return employee_id


def get_employees() -> list[tuple]:
    """Return all employees ordered by ID."""

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM employees ORDER BY id"
            )
            employees = cursor.fetchall()

    return employees


def get_employee(employee_id: int) -> tuple | None:
    """Return an employee by ID, or None if not found."""

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM employees WHERE id = %s",
                (employee_id,)
            )
            employee = cursor.fetchone()

    return employee


def update_salary(employee_id: int, salary: float) -> bool:
    """Update an employee's salary and return success status."""

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                UPDATE employees
                SET salary = %s
                WHERE id = %s
                """,
                (salary, employee_id)
            )
            updated = cursor.rowcount > 0

    return updated


def delete_employee(employee_id: int) -> bool:
    """Delete an employee and return success status."""

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM employees WHERE id = %s",
                (employee_id,)
            )
            deleted = cursor.rowcount > 0

    return deleted