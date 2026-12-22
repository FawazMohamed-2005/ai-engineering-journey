"""ORM models: an employee can be assigned multiple tasks."""
from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = (
        CheckConstraint("salary > 0", name="valid_salary"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150), unique=True)
    department: Mapped[str] = mapped_column(String(100))
    salary: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    # Prevent ORM from nulling task foreign keys when deleting a parent.
    # PostgreSQL rejects deletion while tasks still reference the employee.
    tasks: Mapped[list["Task"]] = relationship(
        back_populates="employee",
        passive_deletes="all",
    )


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id"), index=True
    )

    employee: Mapped["Employee"] = relationship(back_populates="tasks")
