"""Menu-driven Student Record and Academic Management System.

Run: python main.py
Student name / roll number can be added to the submission README before submission.
Records are held in memory and reset when the application exits.
"""

from student_management import StudentManagementSystem


def read_list(prompt):
    """Read comma-separated values and return a cleaned list."""
    while True:
        values = [item.strip() for item in input(prompt).split(",") if item.strip()]
        if values:
            return values
        print("Please enter at least one value.")


def read_number_list(prompt):
    """Read comma-separated numeric values."""
    while True:
        try:
            values = [float(item.strip()) for item in input(prompt).split(",") if item.strip()]
            if not values:
                raise ValueError
            return values
        except ValueError:
            print("Enter one or more numbers separated by commas.")


def read_profile():
    print("\n--- Enter Student Details ---")
    roll = input("Roll number: ").strip()
    registration = input("Registration number: ").strip()
    dob = input("Date of birth (DD-MM-YYYY): ").strip()
    name = input("Student name: ").strip()
    department = input("Department: ").strip()
    subjects = read_list("Subjects (comma separated): ")
    marks = read_number_list("Marks for each subject (comma separated): ")
    attendance = read_number_list("Attendance % for each subject (comma separated): ")
    address = input("Address: ").strip()
    email = input("Email ID: ").strip()
    clubs = input("Student clubs (comma separated; leave blank if none): ").split(",")
    clubs = [club.strip() for club in clubs if club.strip()]
    return {
        "identifiers": (roll, registration, dob),
        "name": name,
        "department": department,
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance,
        "address": address,
        "email": email,
        "clubs": clubs
    }


def display_student(student):
    if not student:
        print("Student record not found.")
        return
    roll, registration, dob = student["identifiers"]
    print("-" * 54)
    print(f"Roll number      : {roll}")
    print(f"Registration no. : {registration}")
    print(f"Date of birth    : {dob}")
    print(f"Name             : {student['name']}")
    print(f"Department       : {student['department']}")
    print(f"Subjects         : {', '.join(student['subjects'])}")
    print(f"Marks            : {', '.join(map(str, student['marks']))}")
    print(f"Average marks    : {student['average']:.2f}")
    print(f"Attendance       : {', '.join(str(x) + '%' for x in student['attendance'])}")
    print(f"Address          : {student['address']}")
    print(f"Email            : {student['email']}")
    print(f"Clubs            : {', '.join(student['clubs']) if student['clubs'] else 'None'}")
    print("-" * 54)


def add_student(system):
    try:
        system.add_student(read_profile())
        print("Student record added successfully.")
    except ValueError as error:
        print("Could not add student:", error)


def update_student(system):
    roll = input("Enter roll number to update: ").strip()
    current = system.search_student(roll)
    if not current:
        print("Student not found.")
        return
    print("Leave a field blank to keep its current value.")
    updates = {}
    for field in ("name", "department", "address", "email"):
        value = input(f"{field.title()} [{current[field]}]: ").strip()
        if value:
            updates[field] = value
    subjects = input("Subjects (comma separated, blank to keep): ").strip()
    if subjects:
        updates["subjects"] = [x.strip() for x in subjects.split(",") if x.strip()]
    marks = input("Marks (comma separated, blank to keep): ").strip()
    if marks:
        try:
            updates["marks"] = [float(x.strip()) for x in marks.split(",") if x.strip()]
        except ValueError:
            print("Invalid marks. Update cancelled.")
            return
    attendance = input("Attendance percentages (comma separated, blank to keep): ").strip()
    if attendance:
        try:
            updates["attendance"] = [float(x.strip()) for x in attendance.split(",") if x.strip()]
        except ValueError:
            print("Invalid attendance. Update cancelled.")
            return
    clubs = input("Clubs (comma separated, blank to keep): ").strip()
    if clubs:
        updates["clubs"] = [x.strip() for x in clubs.split(",") if x.strip()]
    try:
        system.update_student(roll, updates)
        print("Student record updated successfully.")
    except ValueError as error:
        print("Could not update record:", error)


def show_report(system):
    report = system.generate_report()
    print("\n--- Academic Summary Report ---")
    print("Total students :", report["total_students"])
    print("Departments    :", ", ".join(sorted(report["departments"])) or "None")
    print("Subjects       :", ", ".join(sorted(report["subjects"])) or "None")
    print("Student clubs  :", ", ".join(sorted(report["clubs"])) or "None")
    average = report["class_average"]
    print("Class average  :", f"{average:.2f}" if average is not None else "No marks available")
    print("Highest scorer :")
    display_student(report["highest_scorer"])


def main():
    system = StudentManagementSystem()
    menu = """
========== STUDENT RECORD & ACADEMIC MANAGEMENT ==========
1. Add student
2. Search student by roll number
3. Update student record
4. Delete student record
5. Display all students
6. Calculate average marks
7. Find highest scorer
8. List students by department
9. Count students
10. Generate academic report
0. Exit
"""
    while True:
        print(menu)
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_student(system)
        elif choice == "2":
            display_student(system.search_student(input("Roll number: ")))
        elif choice == "3":
            update_student(system)
        elif choice == "4":
            roll = input("Roll number to delete: ").strip()
            print("Record deleted." if system.delete_student(roll) else "Student not found.")
        elif choice == "5":
            records = system.list_students()
            if not records:
                print("No student records available.")
            for student in records:
                display_student(student)
        elif choice == "6":
            average = system.class_average()
            print("Class average:", f"{average:.2f}" if average is not None else "No marks available.")
        elif choice == "7":
            display_student(system.highest_scorer())
        elif choice == "8":
            department = input("Department: ").strip()
            records = system.by_department(department)
            if not records:
                print("No students found in this department.")
            for student in records:
                display_student(student)
        elif choice == "9":
            print("Total students:", system.count_students())
        elif choice == "10":
            show_report(system)
        elif choice == "0":
            print("Thank you for using the Student Management System.")
            break
        else:
            print("Invalid choice. Please select an option from 0 to 10.")


if __name__ == "__main__":
    main()
