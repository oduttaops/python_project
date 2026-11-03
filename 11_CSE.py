"""
Student Record Management System
Group 11 | IT Workshop (Python Programming)
Budge Budge Institute of Technology, Kolkata

Run: python 11_CSE.py
The program stores records in student_records.csv in the same folder.
"""

import csv
import os
from datetime import datetime

FILE_NAME = "student_records.csv"
FIELDNAMES = [
    "student_id", "roll_no", "name", "department", "semester",
    "email", "phone", "marks", "created_at"
]


def read_int(prompt, minimum=None, maximum=None):
    """Read and validate an integer, optionally within a range."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Please enter a value no greater than {maximum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_nonempty(prompt):
    """Read text and reject blank input."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank. Please try again.")


def load_students():
    """Load records from CSV; return an empty list if the file is absent."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return [
                {field: row.get(field, "") for field in FIELDNAMES}
                for row in reader
            ]
    except (OSError, csv.Error) as error:
        print(f"Error reading student records: {error}")
        return []


def save_students(students):
    """Save all records to the CSV file."""
    try:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(students)
        return True
    except (OSError, csv.Error) as error:
        print(f"Error saving student records: {error}")
        return False


def next_student_id(students):
    """Generate the next numeric ID, starting at 1101."""
    numeric_ids = []
    for student in students:
        try:
            numeric_ids.append(int(student["student_id"]))
        except (ValueError, TypeError):
            continue
    return str(max(numeric_ids, default=1100) + 1)


def print_student(student):
    """Display one student's details."""
    print("-" * 60)
    print(f"Student ID : {student['student_id']}")
    print(f"Roll Number: {student['roll_no']}")
    print(f"Name       : {student['name']}")
    print(f"Department : {student['department']}")
    print(f"Semester   : {student['semester']}")
    print(f"Email      : {student['email']}")
    print(f"Phone      : {student['phone']}")
    print(f"Marks      : {student['marks']}")
    print(f"Created at : {student['created_at']}")
    print("-" * 60)


def add_student():
    students = load_students()
    print("\n--- Add Student ---")
    roll_no = read_nonempty("Enter roll number: ")

    if any(s["roll_no"].casefold() == roll_no.casefold() for s in students):
        print("A student with this roll number already exists.")
        return

    name = read_nonempty("Enter student name: ")
    department = read_nonempty("Enter department: ")
    semester = read_int("Enter semester: ", 1)
    email = read_nonempty("Enter email: ")
    phone = read_nonempty("Enter phone number: ")
    marks = read_int("Enter marks (0-100): ", 0, 100)

    student = {
        "student_id": next_student_id(students),
        "roll_no": roll_no,
        "name": name,
        "department": department,
        "semester": str(semester),
        "email": email,
        "phone": phone,
        "marks": str(marks),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    students.append(student)

    if save_students(students):
        print(f"Student record saved successfully. Student ID: {student['student_id']}")


def view_students():
    students = load_students()
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return
    for student in students:
        print_student(student)
    print(f"Total records: {len(students)}")


def find_student_by_id(students, student_id):
    for student in students:
        if student["student_id"] == student_id:
            return student
    return None


def update_student():
    students = load_students()
    print("\n--- Update Student Record ---")
    student_id = read_nonempty("Enter student ID to update: ")
    student = find_student_by_id(students, student_id)

    if student is None:
        print("Student ID not found.")
        return

    print("Press Enter to keep the existing value.")
    fields = [
        ("roll_no", "Roll number"),
        ("name", "Name"),
        ("department", "Department"),
        ("semester", "Semester"),
        ("email", "Email"),
        ("phone", "Phone"),
        ("marks", "Marks"),
    ]
    for key, label in fields:
        current = student[key]
        new_value = input(f"{label} [{current}]: ").strip()
        if not new_value:
            continue
        if key == "semester":
            try:
                if int(new_value) < 1:
                    raise ValueError
            except ValueError:
                print("Invalid semester; keeping the previous value.")
                continue
        if key == "marks":
            try:
                number = int(new_value)
                if not 0 <= number <= 100:
                    raise ValueError
                new_value = str(number)
            except ValueError:
                print("Marks must be between 0 and 100; keeping previous value.")
                continue
        if key == "roll_no" and any(
            s is not student and s["roll_no"].casefold() == new_value.casefold()
            for s in students
        ):
            print("That roll number is already in use; keeping previous value.")
            continue
        student[key] = new_value

    if save_students(students):
        print("Student record updated successfully.")


def search_student():
    students = load_students()
    print("\n--- Search Student ---")
    term = read_nonempty("Enter student ID / roll number / name: ").casefold()
    matches = [
        student for student in students
        if term in student["student_id"].casefold()
        or term in student["roll_no"].casefold()
        or term in student["name"].casefold()
    ]
    if not matches:
        print("No matching student record found.")
        return
    for student in matches:
        print_student(student)


def delete_student():
    students = load_students()
    print("\n--- Delete Student Record ---")
    student_id = read_nonempty("Enter student ID to delete: ")
    student = find_student_by_id(students, student_id)

    if student is None:
        print("Student ID not found.")
        return

    print_student(student)
    confirm = input("Are you sure you want to delete this record? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        if save_students(students):
            print("Student record deleted successfully.")
    else:
        print("Deletion cancelled.")


def show_report():
    students = load_students()
    print("\n--- Summary Report ---")
    total = len(students)
    if total == 0:
        print("No student records found.")
        print("Total students: 0")
        print("Average marks: 0.00")
        return
    marks = []
    for student in students:
        try:
            marks.append(float(student["marks"]))
        except (ValueError, TypeError):
            continue
    average = sum(marks) / len(marks) if marks else 0
    print(f"Total students: {total}")
    print(f"Average marks : {average:.2f}")


def main():
    """Display the menu until the user chooses Exit."""
    while True:
        print("\n" + "=" * 48)
        print("       STUDENT RECORD MANAGEMENT SYSTEM")
        print("=" * 48)
        print("1. Add student")
        print("2. View all records")
        print("3. Update record")
        print("4. Search student")
        print("5. Delete record")
        print("6. Summary report")
        print("0. Exit")

        choice = read_int("Enter your choice (0-6): ", 0, 6)

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            update_student()
        elif choice == 4:
            search_student()
        elif choice == 5:
            delete_student()
        elif choice == 6:
            show_report()
        elif choice == 0:
            print("Thank you for using Student Record Management System.")
            break


if __name__ == "__main__":
    main()
