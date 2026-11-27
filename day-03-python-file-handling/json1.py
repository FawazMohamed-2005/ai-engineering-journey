
import json

FILE_NAME = "students.json"


def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def load_students():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Invalid JSON data found.")
        raise


def find_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student

    return None


def add_student(students):
    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ").strip()
    marks = int(input("Enter marks (0-100): "))

    if find_student(students, student_id):
        print("Student ID already exists.")
        return

    if not name:
        print("Student name cannot be empty.")
        return

    if not 0 <= marks <= 100:
        print("Invalid marks.")
        return

    student = {
        "id": student_id,
        "name": name,
        "marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No students available.")
        return

    print("\n===== STUDENTS =====")

    for student in students:
        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Marks: {student['marks']}"
        )


def update_marks(students):
    student_id = int(input("Enter student ID: "))

    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    marks = int(input("Enter new marks: "))

    if not 0 <= marks <= 100:
        print("Invalid marks.")
        return

    student["marks"] = marks
    save_students(students)

    print("Marks updated successfully!")


def delete_student(students):
    student_id = int(input("Enter student ID: "))

    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    students.remove(student)
    save_students(students)

    print("Student deleted successfully!")


def find_topper(students):
    if not students:
        print("No students available.")
        return

    topper = max(students, key=lambda student: student["marks"])

    print("\n===== TOPPER =====")
    print(f"Name: {topper['name']}")
    print(f"Marks: {topper['marks']}")


def main():
    try:
        students = load_students()
    except json.JSONDecodeError:
        print("Please repair students.json before restarting.")
        return

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Marks")
        print("4. Delete Student")
        print("5. Find Topper")
        print("6. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:
                add_student(students)

            elif choice == 2:
                view_students(students)

            elif choice == 3:
                update_marks(students)

            elif choice == 4:
                delete_student(students)

            elif choice == 5:
                find_topper(students)

            elif choice == 6:
                print("Exiting...")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid input. Please enter valid numbers.")

        except OSError as error:
            print(f"File operation failed: {error}")


if __name__ == "__main__":
    main()
