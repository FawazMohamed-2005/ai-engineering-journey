"""Reusable database operations using SQLAlchemy 2.x ORM."""
from decimal import Decimal

from sqlalchemy import func, select

from database import SessionLocal
from models import Employee, Task


def add_employee(name: str, email: str, department: str, salary: Decimal) -> int:
    """Add an employee and return the generated primary key."""
    with SessionLocal() as session:
        employee = Employee(
            name=name, email=email, department=department, salary=salary
        )
        session.add(employee)
        session.commit()
        session.refresh(employee)
        return employee.id


def get_employees() -> list[Employee]:
    with SessionLocal() as session:
        return list(session.scalars(select(Employee).order_by(Employee.id)).all())


def get_employee(employee_id: int) -> Employee | None:
    with SessionLocal() as session:
        return session.get(Employee, employee_id)


def update_salary(employee_id: int, salary: Decimal) -> bool:
    with SessionLocal() as session:
        employee = session.get(Employee, employee_id)
        if employee is None:
            return False
        employee.salary = salary
        session.commit()
        return True


def delete_employee(employee_id: int) -> bool:
    """Delete an employee; an employee with tasks cannot be deleted."""
    with SessionLocal() as session:
        employee = session.get(Employee, employee_id)
        if employee is None:
            return False
        session.delete(employee)
        session.commit()
        return True


def get_by_department(department: str) -> list[Employee]:
    with SessionLocal() as session:
        stmt = select(Employee).where(Employee.department == department)
        return list(session.scalars(stmt).all())


def get_high_salary_employees(
    threshold: Decimal = Decimal("50000"),
) -> list[Employee]:
    with SessionLocal() as session:
        stmt = (
            select(Employee)
            .where(Employee.salary > threshold)
            .order_by(Employee.salary.desc(), Employee.id)
        )
        return list(session.scalars(stmt).all())


def search_employees(search: str) -> list[Employee]:
    with SessionLocal() as session:
        stmt = select(Employee).where(Employee.name.ilike(f"%{search}%"))
        return list(session.scalars(stmt).all())


def get_highest_paid_employee() -> Employee | None:
    with SessionLocal() as session:
        stmt = select(Employee).order_by(Employee.salary.desc(), Employee.id).limit(1)
        return session.scalars(stmt).first()


def get_paginated_employees(page: int = 1, limit: int = 10) -> list[Employee]:
    if page < 1 or limit < 1:
        raise ValueError("Page and limit must be positive")
    with SessionLocal() as session:
        stmt = (
            select(Employee)
            .order_by(Employee.id)
            .limit(limit)
            .offset((page - 1) * limit)
        )
        return list(session.scalars(stmt).all())


def get_employee_count() -> int:
    with SessionLocal() as session:
        return session.scalar(select(func.count(Employee.id))) or 0


def get_department_report() -> list[tuple]:
    with SessionLocal() as session:
        stmt = (
            select(Employee.department, func.count(Employee.id), func.avg(Employee.salary))
            .group_by(Employee.department)
            .order_by(Employee.department)
        )
        return [tuple(row) for row in session.execute(stmt).all()]


def add_task(title: str, employee_id: int) -> int:
    with SessionLocal() as session:
        task = Task(title=title, employee_id=employee_id)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task.id


def get_employee_tasks(employee_id: int) -> list[Task] | None:
    with SessionLocal() as session:
        employee = session.get(Employee, employee_id)
        if employee is None:
            return None
        # Load the relationship before the session closes.
        return list(employee.tasks)


def get_task_report() -> list[tuple]:
    with SessionLocal() as session:
        stmt = (
            select(Employee.name, Task.title)
            .join(Task, Employee.id == Task.employee_id)
            .order_by(Employee.id, Task.id)
        )
        return [tuple(row) for row in session.execute(stmt).all()]


def delete_task(task_id: int) -> bool:
    with SessionLocal() as session:
        task = session.get(Task, task_id)
        if task is None:
            return False
        session.delete(task)
        session.commit()
        return True


def add_employees_atomic(employees: list[dict]) -> list[int]:
    """Insert all supplied employees in one transaction, or none on failure.

    Each dictionary contains name, email, department and Decimal salary.
    """
    with SessionLocal.begin() as session:
        objects = [Employee(**data) for data in employees]
        session.add_all(objects)
        session.flush()
        ids = [employee.id for employee in objects]
    return ids
