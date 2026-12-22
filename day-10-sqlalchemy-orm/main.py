from operations import update_salary, delete_employee
from decimal import Decimal

print(update_salary(1, Decimal("75000")))
print(delete_employee(2))