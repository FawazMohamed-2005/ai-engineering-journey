import psycopg
from operations import (
    add_employee,
    get_employees,
    get_employee,
    update_salary,
    delete_employee
)


def main():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Find Employee by ID")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        try:
            if choice == "1":
                name = input("Enter name: ")
                email = input("Enter email: ")
                dept = input("Enter department: ")
                salary = float(input("Enter salary: "))

                e_id = add_employee(name, email, dept, salary)
                print(f"Employee created with ID: {e_id}")

            elif choice == "2":
                employees = get_employees()

                if not employees:
                    print("No employees found")
                else:
                    for employee in employees:
                        print(employee)

            elif choice == "3":
                employee_id = int(input("Enter employee ID: "))
                employee = get_employee(employee_id)

                if employee is not None:
                    print(employee)
                else:
                    print("Employee not found")

            elif choice == "4":
                employee_id = int(input("Enter employee ID: "))
                salary = float(input("Enter new salary: "))

                if update_salary(employee_id, salary):
                    print("Salary updated successfully")
                else:
                    print("Employee not found")

            elif choice == "5":
                employee_id = int(input("Enter employee ID: "))

                if delete_employee(employee_id):
                    print("Employee deleted successfully")
                else:
                    print("Employee not found")

            elif choice == "6":
                print("Exiting...")
                break

            else:
                print("Invalid choice")

        except ValueError:
            print("Invalid numeric input")

        except psycopg.errors.UniqueViolation:
            print("Employee email already exists")

        except psycopg.errors.CheckViolation:
            print("Salary must be greater than zero")

        except psycopg.errors.NotNullViolation as e:
            print(f"{e.diag.column_name} cannot be null")

        except psycopg.OperationalError:
            print("Database connection or operational error")

        except psycopg.Error:
            print("Database operation failed")


if __name__ == "__main__":
    main()