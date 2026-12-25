from fastapi import APIRouter, HTTPException, status
from schemas import (
    Employee,
    EmployeeUpdate,
    EmployeeResponse,
    EmployeePublicResponse
)
import storage

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# CREATE
@router.post(
    "",
    status_code=201,
    response_model=EmployeeResponse
)
def add_employee(employee: Employee):

    for emp in storage.employees.values():
        if emp["email"] == employee.email:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

    storage.employees[storage.next_id] = {
        "id": storage.next_id,
        **employee.model_dump()
    }

    result = storage.employees[storage.next_id]
    storage.next_id += 1

    return result


# READ ALL
@router.get("", response_model=list[EmployeeResponse])
def get_employees():
    return list(storage.employees.values())


# READ BY ID
@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):

    if employee_id not in storage.employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return storage.employees[employee_id]


# PUBLIC RESPONSE
@router.get(
    "/{employee_id}/public",
    response_model=EmployeePublicResponse
)
def get_public_employee(employee_id: int):

    if employee_id not in storage.employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return storage.employees[employee_id]


# FULL UPDATE
@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee: Employee):

    if employee_id not in storage.employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    for emp in storage.employees.values():
        if (
            emp["email"] == employee.email
            and emp["id"] != employee_id
        ):
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

    storage.employees[employee_id] = {
        "id": employee_id,
        **employee.model_dump()
    }

    return storage.employees[employee_id]


# PARTIAL UPDATE
@router.patch("/{employee_id}", response_model=EmployeeResponse)
def patch_employee(employee_id: int, employee: EmployeeUpdate):

    if employee_id not in storage.employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    update_data = employee.model_dump(exclude_unset=True)

    if any(value is None for value in update_data.values()):
        raise HTTPException(
            status_code=422,
            detail="Fields cannot be null"
        )

    if "email" in update_data and any(
        emp["email"] == update_data["email"]
        and emp["id"] != employee_id
        for emp in storage.employees.values()
    ):
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    updated_employee = storage.employees[employee_id].copy()
    updated_employee.update(update_data)

    storage.employees[employee_id] = updated_employee

    return updated_employee


# DELETE
@router.delete("/{employee_id}")
def delete_employee(employee_id: int):

    if employee_id not in storage.employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    del storage.employees[employee_id]

    return {"message": "Employee deleted successfully"}