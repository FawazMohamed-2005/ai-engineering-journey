# Day 10 — SQLAlchemy ORM

Employee and Task Management System, part of the 30-day AI Engineering Journey.

This project rebuilds the Day 9 raw SQL application using SQLAlchemy 2.x, PostgreSQL and Psycopg 3. It adds search, filtering, pagination, aggregate reports and a one-to-many task relationship.

## Project structure

```text
day-10-sqlalchemy-orm/
├── database.py       # Engine, database URL, SessionLocal and Base
├── models.py         # Employee and Task ORM models
├── operations.py     # CRUD, queries, reports and relationships
├── main.py           # CLI menu and exception handling
├── requirements.txt  # Supported dependency versions
├── .env.example      # Public configuration template
├── .gitignore        # Excludes database secrets and generated files
└── README.md
```

## Setup (Windows CMD / VS Code)

Install PostgreSQL and Python first. From this folder:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
copy .env.example .env
```

Edit .env to use your actual local database password. Do not overwrite an existing working .env. Never commit it.

Create the database if it doesn't already exist:

```cmd
psql -U postgres -d postgres -c "CREATE DATABASE employee_orm_db;"
```

Run:

```cmd
python main.py
```

The program creates missing tables using Base.metadata.create_all(bind=engine). No separate schema.sql is required.

If you already created the Day 10 employees table with id, name, email, department and salary, you can keep using it. If you added other required columns such as joining_date, supply them in your model and insert operations, or use a fresh practice database named in DB_NAME. create_all() does not alter existing tables. Do not drop existing data to resolve a model mismatch.

Set DB_ECHO=true in your private .env to inspect generated SQL. The default is false because SQL logs can include employee data. For local learning we use a local PostgreSQL user; production deployments should use a dedicated least-privileged database role.

## 1. What is ORM?

Object Relational Mapping maps Python classes to relational tables, instances to records, and mapped attributes to columns.

Workflow:

```text
Python application → ORM Session → SQLAlchemy Engine → Psycopg → PostgreSQL
```

SQLAlchemy generates SQL and uses the driver. PostgreSQL executes the SQL and persists the data.

| Raw SQL (Day 9) | SQLAlchemy (Day 10) |
|---|---|
| Write an INSERT statement | session.add(Employee(...)) |
| SELECT by primary key + fetchone() | session.get(Employee, id) |
| SELECT + fetchall() | session.scalars(select(Employee)).all() |
| UPDATE statement | Change a mapped object's attribute |
| DELETE statement | session.delete(object) |
| psycopg connection context | SQLAlchemy Session context |

Mongoose analogy: a Mongoose model corresponds roughly to a SQLAlchemy mapped model, a document to an ORM instance, and populate() to loading relationships. SQLAlchemy maps relational tables, rather than document collections.

## 2. Database configuration

```python
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password="your_password",  # placeholder only
    host="localhost",
    port=5432,
    database="employee_orm_db",
)
engine = create_engine(url)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass
```

The real implementation reads credentials from .env. URL.create() accepts passwords containing special characters without manually URL-encoding them.

| Component | Purpose |
|---|---|
| URL.create() | Builds structured connection information |
| create_engine() | Manages connection pool and dialect |
| sessionmaker() | Configures a reusable session factory |
| SessionLocal() | Creates a session to perform database work |
| DeclarativeBase | Registry and metadata foundation for mapped classes |
| echo=True | Logs generated SQL for debugging |

Engine creation is lazy: an actual connection is normally requested when work begins. Verify connectivity with:

```python
from sqlalchemy import text
from database import engine

with engine.connect() as conn:
    print(conn.execute(text("SELECT current_database()")).scalar())
```

A ROLLBACK log after this read-only test is normal. The connection cleans up its uncommitted transaction.

## 3. ORM models

```python
class Employee(Base):
    __tablename__ = "employees"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150), unique=True)
    department: Mapped[str] = mapped_column(String(100))
    salary: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    __table_args__ = (CheckConstraint("salary > 0", name="valid_salary"),)
```

The actual model also defines the tasks relationship.

| SQL concept | ORM syntax |
|---|---|
| Table name | __tablename__ |
| INTEGER | Mapped[int] |
| VARCHAR(100) | mapped_column(String(100)) |
| NUMERIC(10,2) | mapped_column(Numeric(10, 2)) with Decimal |
| Primary key | primary_key=True |
| Unique constraint | unique=True |
| CHECK | CheckConstraint() in __table_args__ |
| Foreign key | ForeignKey("employees.id") |
| Nullable | Mapped[int \| None] or nullable=True |

Useful model practice extensions (not part of the current schema):

```python
from datetime import date
from sqlalchemy import Date

age: Mapped[int | None] = mapped_column()
is_active: Mapped[bool] = mapped_column(default=True)
joining_date: Mapped[date] = mapped_column(Date)
```

default=True is a Python-side insertion default, not a server-side default. Existing database schemas require migrations for changes. Use Alembic later.

```python
from database import Base, engine
from models import Employee, Task
Base.metadata.create_all(bind=engine)
```

Import models first to register their metadata. The script uses PostgreSQL's automatically generated integer primary keys; do not manually assign IDs when inserting ordinary employee/task records.

## 4. Session and object lifecycle

A session tracks ORM objects and coordinates database operations and transactions.

```python
with SessionLocal() as session:
    employee = Employee(
        name="Arun", email="arun@example.com",
        department="Engineering", salary=Decimal("55000")
    )
    session.add(employee)
    session.commit()
    session.refresh(employee)
    print(employee.id)
```

- Construct object: transient (Python memory only).
- add(): pending insertion, usually no immediate INSERT.
- flush(): sends pending SQL; generated IDs become available; changes not yet committed.
- commit(): flushes and commits the transaction; objects normally expire by default.
- refresh(): reloads the object from the database.
- close(): releases session resources; loaded objects become detached.

Do not use a session as a global shared mutable object across requests. We create a short-lived session for each operation in this CLI.

## 5. CRUD reference

```python
# CREATE
session.add(employee)
session.commit()
session.refresh(employee)

# READ ONE (primary key only)
employee = session.get(Employee, employee_id)

# READ ALL
employees = session.scalars(select(Employee)).all()

# UPDATE
employee = session.get(Employee, employee_id)
if employee is not None:
    employee.salary = Decimal("75000")
    session.commit()

# DELETE
employee = session.get(Employee, employee_id)
if employee is not None:
    session.delete(employee)
    session.commit()
```

| Function | Return value |
|---|---|
| add_employee | Generated employee ID |
| get_employees | List of Employee objects |
| get_employee | Employee or None |
| update_salary | True if found and committed, otherwise False |
| delete_employee | True if found and committed, otherwise False; constraint errors propagate |

The CLI handles exceptions outside database operations, after the session context has cleaned up. Raw SQL equivalent operations use execute(), fetch methods, rowcount and RETURNING.

## 6. Filtering, ordering, pagination and aggregates

```python
from sqlalchemy import select, or_, func

# Multiple conditions (AND)
stmt = select(Employee).where(
    Employee.department == "Engineering", Employee.salary > 50000
)

# OR
stmt = select(Employee).where(
    or_(Employee.department == "IT", Employee.department == "HR")
)

# Descending salary, then ascending name
stmt = select(Employee).order_by(Employee.salary.desc(), Employee.name.asc())

# Page 2, 10 rows per page
stmt = select(Employee).order_by(Employee.id).limit(10).offset(10)

# Case-insensitive search
stmt = select(Employee).where(Employee.name.ilike("%ar%"))

# Highest paid; deterministic tie-break on id
stmt = select(Employee).order_by(Employee.salary.desc(), Employee.id).limit(1)
employee = session.scalars(stmt).first()

# Count
total = session.scalar(select(func.count(Employee.id)))

# Grouped report
stmt = select(
    Employee.department, func.count(Employee.id), func.avg(Employee.salary)
).group_by(Employee.department)
rows = session.execute(stmt).all()
```

| SQL | SQLAlchemy |
|---|---|
| WHERE | .where(...) |
| AND | Multiple where() conditions |
| OR | or_(...) |
| ORDER BY | .order_by(...) |
| ASC, DESC | .asc(), .desc() |
| LIMIT | .limit(n) |
| OFFSET | .offset(n) |
| IN | .in_(values) |
| BETWEEN | .between(low, high) |
| LIKE / ILIKE | .like(pattern) / .ilike(pattern) |
| IS NULL | .is_(None) |
| IS NOT NULL | .is_not(None) |
| COUNT, AVG, SUM, MIN, MAX | func.count(), func.avg(), etc. |
| GROUP BY, HAVING | .group_by(), .having() |

Use .all() or .first() on the result object, not on select(). A select statement constructs the query; session.scalars(stmt) executes it and exposes the first selected item from every row. session.execute(stmt) is appropriate for multiple selected columns. session.scalar(stmt) returns the first scalar value.

Pagination offset = (page - 1) * limit. Validate positive page and limit; order by a unique column for stable ordering. A database LIMIT 1 ensures a highest-paid query returns at most one row. first() alone does not add SQL LIMIT.

## 7. Relationships and joins

An employee has zero or more tasks, and each task belongs to one employee.

```text
employees (1) ────── (N) tasks
  id (PK)                id (PK)
  name                   title
  email                  employee_id (FK)
  department
  salary
```

Inside Employee:

```python
tasks: Mapped[list["Task"]] = relationship(
    back_populates="employee", passive_deletes="all"
)
```

Inside Task:

```python
employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id"), index=True)
employee: Mapped["Employee"] = relationship(back_populates="tasks")
```

ForeignKey defines a database-level constraint; relationship provides Python object navigation without adding a second database column. back_populates connects both directions.

- task.employee_id: integer identifying the employee.
- task.employee: a single Employee object.
- task.employee.name: a single name.
- employee.tasks: a list of Task objects.

Access lazy relationships while the session is open, or explicitly eager-load with selectinload(). Returned Employee objects from ordinary read functions can be used for loaded scalar fields; do not access an unloaded relationship after the session closes. get_employee_tasks() loads tasks before closing.

Explicit join:

```python
stmt = select(Employee.name, Task.title).join(
    Task, Employee.id == Task.employee_id
)
rows = session.execute(stmt).all()
```

This project deliberately preserves assigned tasks: deletion of an employee with existing tasks is rejected by the foreign key. Delete the tasks first if that is intended. No automatic cascading deletion of task data.

## 8. Transactions and exceptions

Manual transaction pattern (exception escapes the block or explicit rollback):

```python
with SessionLocal() as session:
    try:
        session.add(employee)
        session.commit()
    except Exception:
        session.rollback()
        raise
```

Automatic transaction context:

```python
with SessionLocal.begin() as session:
    session.add_all([employee1, employee2])
```

SessionLocal() alone does not automatically commit. SessionLocal.begin() commits on successful exit and rolls back when an exception escapes. If the second insert violates a constraint, neither employee in the same uncommitted transaction is saved. This demonstrates atomicity.

The project includes add_employees_atomic() to practise inserting multiple employees in one transaction.

```python
from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError
import psycopg

try:
    # call database operation
    ...
except IntegrityError as error:
    if isinstance(error.orig, psycopg.errors.UniqueViolation):
        print("Duplicate value")
    print(error.orig.diag.constraint_name)
except OperationalError:
    print("Database connection/operation error")
except SQLAlchemyError:
    print("Database error")
```

IntegrityError wraps constraints such as unique, check, not-null and foreign key violations. With Psycopg 3, error.orig is the underlying driver exception; diagnostics can identify the constraint or column when available. Never expose raw database error details to public API users.

## 9. Manual testing checklist

- Add an employee and retrieve by ID.
- Try adding a duplicate email; check that the original data is preserved.
- Try a zero, negative or invalid salary; expect input rejection.
- Search names without case sensitivity; filter department and salary.
- Update and delete a nonexistent employee; expect False / not found.
- Check that pages have the requested row count in ID order.
- Assign multiple tasks to an employee; verify the task report.
- Try assigning a task to a nonexistent employee; expect a foreign key error.
- Try deleting an employee with tasks; expect a constraint error.
- Delete those tasks, then delete the employee.
- Restart the app and verify persistence.

## 10. GitHub workflow

Run from the repository root (after ensuring unrelated changes are saved):

```cmd
git status
git switch main
git pull --ff-only origin main
git switch -c feature/day-10-sqlalchemy-orm
git add day-10-sqlalchemy-orm/
git diff --cached --name-only
git status
git commit -m "Day 10: SQLAlchemy ORM employee and task management"
git push -u origin feature/day-10-sqlalchemy-orm
```

Verify .env, .venv and __pycache__ are not staged. The .env.example template is safe to commit. If a secret was previously tracked, ignoring it is not sufficient; remove it from tracking and rotate exposed credentials.

Open and merge the pull request into main, then synchronize locally:

```cmd
git switch main
git pull --ff-only origin main
```

## Next: Day 11 — FastAPI

Keep the database, model and query patterns. Replace CLI input/output with HTTP request/response handling, and learn per-request database sessions, validation and API error responses.
