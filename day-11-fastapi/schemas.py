from pydantic import BaseModel, Field, EmailStr


class Employee(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str
    salary: float = Field(gt=0)


class EmployeeUpdate(BaseModel):
    name: str | None = Field(
        default=None, min_length=2, max_length=100
    )
    email: EmailStr | None = None
    department: str | None = None
    salary: float | None = Field(default=None, gt=0)


class EmployeeResponse(Employee):
    id: int


class EmployeePublicResponse(BaseModel):
    id: int
    name: str
    department: str