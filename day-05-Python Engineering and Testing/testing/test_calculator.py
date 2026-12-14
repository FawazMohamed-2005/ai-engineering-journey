import pytest

from calculator import add, subtract, divide, is_even

def test_add():
  assert add(10,20)==30

def test_subtract():
  assert subtract(20,10)==10

def test_divide_by_zero():
  with pytest.raises(ValueError):
    divide(10,0)

@pytest.mark.parametrize("number, expected", [
    (4, True),
    (5, False),
    (0, True),
    (-4, True),
    (-5, False)
])
def test_is_even(number, expected):
    assert is_even(number) == expected

import pytest


@pytest.fixture
def employees():
    return [
        {"name": "Arun", "salary": 45000},
        {"name": "Priya", "salary": 55000}
    ]


def test_employee_count(employees):
    assert len(employees) == 2


def test_total_salary(employees):
    total = sum(emp["salary"] for emp in employees)

    assert total == 100000