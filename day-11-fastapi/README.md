# Day 11 — FastAPI Fundamentals & Employee Management REST API

Part of my **AI Engineering Journey**. The goal of Day 11 is to build a REST API with Python, validate requests and responses, and organize endpoints into routers before connecting PostgreSQL and SQLAlchemy.

## 1. Setup and running the application

From the Day 11 directory, using Windows Command Prompt:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install fastapi uvicorn email-validator
python -m pip freeze > requirements.txt
python -m uvicorn main:app --reload
```

For an existing clone, install dependencies using `python -m pip install -r requirements.txt` instead. Check the active interpreter with `python -c "import sys; print(sys.executable)"` if imports fail; it should point to this day's virtual environment.

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

`main:app` means import the object `app` from `main.py`. The reload flag is for development, and Ctrl+C stops the server.

## 2. FastAPI basics

```python
from fastapi import FastAPI

app = FastAPI(title="Employee Management API")

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/health")
def health():
    return {"status": "healthy"}
```

A route decorator associates an HTTP method and URL with a Python function. FastAPI serializes returned dictionaries and lists to JSON. Uvicorn is the ASGI server that runs the application.

## 3. Path and query parameters

Path parameters identify resources. Query parameters control filtering, sorting or pagination.

```python
from fastapi import Query

@app.get("/products/{product_id}")
def product(product_id: int, review: bool = False):
    return {"id": product_id, "review": review}

@app.get("/search")
def search(
    department: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100)
):
    offset = (page - 1) * limit
    return {"department": department, "offset": offset, "limit": limit}
```

Examples: `/products/2?review=true` and `/search?department=Engineering&page=2&limit=10`. Page 2 with a limit of 10 has offset 10. These are independent teaching examples, not extra routes in the final Employee API.

## 4. Pydantic request validation

```python
from pydantic import BaseModel, Field, EmailStr

class Employee(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str
    salary: float = Field(gt=0)
```

When a route parameter is annotated with a Pydantic model, FastAPI normally reads its value from the JSON request body and validates it before the function executes.

| Syntax | Meaning |
| --- | --- |
| `Field(min_length=2)` | Minimum string length |
| `Field(max_length=100)` | Maximum string length |
| `Field(gt=0)` | Greater than zero |
| `Field(ge=0)` | Greater than or equal to zero |
| `Field(lt=100)` | Less than 100 |
| `Field(le=100)` | Less than or equal to 100 |
| `EmailStr` | Email format validation (requires email-validator) |
| `str \| None = None` | Field may be omitted or null |
| `field: str` | Required non-null string |

```python
employee = Employee(
    name="Arun", email="arun@gmail.com",
    department="Engineering", salary=50000
)
print(employee.name)
print(employee.model_dump())   # Pydantic v2: convert to dictionary
```

Pydantic validates data; it does not persist data to the database. Type hints also help FastAPI document endpoints automatically.

## 5. HTTP methods and status codes

| Method | Purpose |
| --- | --- |
| GET | Read |
| POST | Create |
| PUT | Replace/update a complete resource |
| PATCH | Partially update a resource |
| DELETE | Remove a resource |

| Status | Meaning / use |
| --- | --- |
| 200 | Successful read, update or deletion with response |
| 201 | Resource created |
| 204 | Success with no response body |
| 400 | Bad request |
| 401 | Authentication required or invalid |
| 403 | Access forbidden |
| 404 | Resource not found |
| 409 | Conflict, e.g. duplicate email |
| 422 | Request validation failed |
| 500 | Unexpected server error |

```python
from fastapi import HTTPException, status

raise HTTPException(status_code=404, detail="Employee not found")
# Example decorator:
# @router.post("", status_code=status.HTTP_201_CREATED)
```

Raise exceptions rather than returning an error dictionary with a successful status. FastAPI handles the error response.

## 6. Project structure

```text
day-11-fastapi/
├── main.py
├── schemas.py
├── storage.py
├── routers/
│   ├── __init__.py
│   └── employees.py
├── requirements.txt
├── .gitignore
└── README.md
```

- main.py: Application setup and router registration.
- schemas.py: Request and response models.
- storage.py: Temporary in-memory dictionary and ID counter.
- routers/employees.py: CRUD route handlers.
- routers/__init__.py: Empty file marking the package.

## 7. In-memory CRUD

In `storage.py`:

```python
employees = {}
next_id = 1
```

A dictionary keyed by employee ID supports efficient direct lookup. The API returns a list for collections so frontend clients can iterate easily.

In `routers/employees.py`, start with:

```python
from fastapi import APIRouter, HTTPException, status
from schemas import Employee, EmployeeUpdate, EmployeeResponse, EmployeePublicResponse
import storage

router = APIRouter(prefix="/employees", tags=["Employees"])
```

### Create (POST)

```python
@router.post("", status_code=201, response_model=EmployeeResponse)
def add_employee(employee: Employee):
    if any(emp["email"] == employee.email for emp in storage.employees.values()):
        raise HTTPException(status_code=409, detail="Email already exists")
    record = {"id": storage.next_id, **employee.model_dump()}
    storage.employees[storage.next_id] = record
    storage.next_id += 1
    return record
```

The `**` operator unpacks dictionary fields into a new dictionary. The counter is accessed through the storage module, so no global declaration is needed here.

### Read (GET)

```python
@router.get("", response_model=list[EmployeeResponse])
def get_employees():
    return list(storage.employees.values())

@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):
    if employee_id not in storage.employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    return storage.employees[employee_id]
```

Returning the dictionary directly would produce a JSON object keyed by string IDs. Returning its values as a list produces a JSON array, a common REST collection format.

### Replace (PUT)

```python
@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee: Employee):
    if employee_id not in storage.employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    if any(emp["email"] == employee.email and emp["id"] != employee_id
           for emp in storage.employees.values()):
        raise HTTPException(status_code=409, detail="Email already exists")
    storage.employees[employee_id] = {"id": employee_id, **employee.model_dump()}
    return storage.employees[employee_id]
```

The current employee is excluded from the duplicate check so it can retain its own email.

### Partial update (PATCH)

In schemas.py, define optional fields for the PATCH request:

```python
class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    department: str | None = None
    salary: float | None = Field(default=None, gt=0)
```

```python
changes = EmployeeUpdate(salary=60000)
changes.model_dump()                     # includes defaults of None
changes.model_dump(exclude_unset=True)    # {"salary": 60000.0}
```

An omitted field is different from a field explicitly sent as null. In this API all employee fields must be non-null; explicit null is rejected.

```python
@router.patch("/{employee_id}", response_model=EmployeeResponse)
def patch_employee(employee_id: int, employee: EmployeeUpdate):
    if employee_id not in storage.employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    update_data = employee.model_dump(exclude_unset=True)
    if any(value is None for value in update_data.values()):
        raise HTTPException(status_code=422, detail="Fields cannot be null")
    if "email" in update_data and any(
        emp["email"] == update_data["email"] and emp["id"] != employee_id
        for emp in storage.employees.values()
    ):
        raise HTTPException(status_code=409, detail="Email already exists")
    updated = storage.employees[employee_id].copy()
    updated.update(update_data)
    storage.employees[employee_id] = updated
    return updated
```

PUT requires the full request model; PATCH accepts only fields to change, like MongoDB's $set. The dictionary copy is shallow, adequate for these simple fields. An empty PATCH is a valid no-op in this example.

### Delete (DELETE)

```python
@router.delete("/{employee_id}")
def delete_employee(employee_id: int):
    if employee_id not in storage.employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    del storage.employees[employee_id]
    return {"message": "Employee deleted successfully"}
```

Alternatively, an endpoint can return status 204 with no body.

## 8. Response models

Request models validate input. Response models control what the API returns, validate the output, filter extra fields and describe the response in OpenAPI.

In schemas.py:

```python
class EmployeeResponse(Employee):
    id: int

class EmployeePublicResponse(BaseModel):
    id: int
    name: str
    department: str
```

The first inherits all fields and adds ID. The public model intentionally does not inherit Employee because it must omit email and salary.

```python
@router.get("/{employee_id}/public", response_model=EmployeePublicResponse)
def get_public_employee(employee_id: int):
    if employee_id not in storage.employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    return storage.employees[employee_id]
```

Although the complete dictionary is returned from the function, FastAPI only serializes the public fields. This does not implement authentication or authorization; the other endpoints still expose full details. Output validation failure is a backend error, not a client validation error.

## 9. APIRouter and application entry point

```python
# main.py
from fastapi import FastAPI
from routers.employees import router as employee_router

app = FastAPI(title="Employee Management API")
app.include_router(employee_router)

@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}
```

The prefix /employees combines with the relative route paths. An empty path gives /employees; /{employee_id} gives /employees/{employee_id}. Tags group endpoints in Swagger. Without include_router, these routes are not registered.

Request flow: client -> FastAPI application -> router -> Pydantic input validation -> endpoint logic/storage -> response validation -> JSON.

## 10. Endpoint reference and testing

| Method | Endpoint | Success |
| --- | --- | --- |
| GET | / | 200 |
| POST | /employees | 201 |
| GET | /employees | 200 |
| GET | /employees/{employee_id} | 200 |
| GET | /employees/{employee_id}/public | 200 |
| PUT | /employees/{employee_id} | 200 |
| PATCH | /employees/{employee_id} | 200 |
| DELETE | /employees/{employee_id} | 200 |

Example POST or PUT body:

```json
{
  "name": "Arun",
  "email": "arun@gmail.com",
  "department": "Engineering",
  "salary": 50000
}
```

Example PATCH body:

```json
{"salary": 60000}
```

Manual test checklist (Swagger UI):

- Create a valid employee; expect 201 and generated ID.
- Repeat the same email; expect 409.
- Try a negative salary or invalid email; expect 422.
- Retrieve all employees; expect a JSON array.
- Retrieve an unknown ID; expect 404.
- Retrieve public details; confirm email and salary are absent.
- PUT with all fields; confirm ID is preserved.
- PATCH salary only; confirm other fields stay unchanged.
- PATCH with explicit null; expect 422.
- Create a second employee, then update its email to the first employee's email; expect 409.
- Delete an employee; expect 200. Retrieve deleted ID; expect 404.

## 11. Express.js comparison

| MERN / Express | FastAPI |
| --- | --- |
| express() | FastAPI() |
| express.Router() | APIRouter() |
| router.get() | @router.get() |
| app.use() | app.include_router() for route registration |
| req.params | Path parameter arguments |
| req.query | Query parameter arguments |
| req.body | Pydantic request model |
| Joi / Zod | Pydantic validation |
| Mongoose projections | Response models (API-level filtering) |
| npm dependencies | requirements.txt / pip |

## 12. Common mistakes and quick revision

- Use employees.values(), not employee.values() on the incoming Pydantic object.
- Call model_dump() with parentheses before unpacking it.
- Avoid naming a function the same as the storage dictionary.
- For PATCH use exclude_unset=True, and distinguish omitted values from explicit null.
- For email uniqueness exclude the record's own ID when updating.
- Check that the router is included in the app.
- Activate the correct virtual environment before running or installing packages.
- Use python -m uvicorn main:app --reload instead of running main.py directly.

## 13. Git hygiene

Keep .venv/, __pycache__/, *.pyc and .env out of Git. Commit source code, requirements.txt, README and .gitignore. Use a feature branch, review git status and staged changes, push and open a pull request.

## 14. Limitations and next step

This project is for learning. Its records disappear when the process restarts; in-memory storage is not safe for concurrent writes or sharing across workers. Email checks are not database constraints, salary uses a float for simplicity, and there is no authentication or authorization.

**Day 12:** FastAPI + PostgreSQL + SQLAlchemy, database-backed CRUD and dependency injection.

Official documentation for further reading: https://fastapi.tiangolo.com/ and https://docs.pydantic.dev/
