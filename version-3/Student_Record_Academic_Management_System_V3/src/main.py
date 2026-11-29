"""Menu-driven Student Record and Academic Management System - Version 3."""
from .student_service import (add_student, search_student, update_student,
                              delete_student, generate_report, save_report, list_students)
from .storage import load_data


def read_marks():
    raw = input("Enter subject marks separated by commas (example 78,85,91): ")
    try:
        marks = [float(value.strip()) for value in raw.split(",") if value.strip()]
    except ValueError as error:
        raise ValueError("Marks must be numeric.") from error
    if not marks or any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Enter at least one mark, each between 0 and 100.")
    return marks


def read_attendance():
    try:
        present = int(input("Classes attended: "))
        total = int(input("Total classes: "))
    except ValueError as error:
        raise ValueError("Attendance values must be whole numbers.") from error
    if total <= 0 or present < 0 or present > total:
        raise ValueError("Use values where 0 <= attended <= total and total > 0.")
    return present, total


def show_student(student):
    report = generate_report(student)
    print("\n--- STUDENT REPORT ---")
    print(f"Roll No : {report['roll_no']}\nName    : {report['name']}")
    print("Marks   : " + ", ".join(str(m) for m in report["marks"]))
    print(f"Average : {report['average']}%\nGrade   : {report['grade']}")
    print(f"Highest : {report['highest']}\nLowest  : {report['lowest']}")
    print(f"Attendance: {report['present']}/{report['total']} ({report['attendance']}%)")


def menu():
    print("\n========== STUDENT RECORD SYSTEM V3 ==========")
    print("1. Register student\n2. Search student\n3. Update student")
    print("4. Delete student\n5. List all students\n6. Generate and save report")
    print("7. Reload records from file\n0. Exit")


def run():
    try:
        count = len(load_data())
        print(f"Loaded {count} student record(s).")
    except (OSError, ValueError) as error:
        print(f"Could not load records: {error}")
    while True:
        menu()
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                roll = input("Roll number: "); name = input("Student name: ")
                marks = read_marks(); present, total = read_attendance()
                add_student(roll, name, marks, present, total)
                print("Student registered and saved successfully.")
            elif choice == "2":
                student = search_student(input("Enter roll number: "))
                if student is None: print("No student found with that roll number.")
                else: show_student(student)
            elif choice == "3":
                roll = input("Roll number to update: ")
                if search_student(roll) is None: raise LookupError("Student record not found.")
                name = input("New name (press Enter to keep current): ").strip()
                marks_raw = input("New marks comma-separated (press Enter to keep current): ").strip()
                marks = None if not marks_raw else [float(x.strip()) for x in marks_raw.split(",")]
                attendance_raw = input("New attendance attended,total (Enter to keep current): ").strip()
                if attendance_raw:
                    present, total = [int(x.strip()) for x in attendance_raw.split(",")]
                else: present = total = None
                update_student(roll, name or None, marks, present, total)
                print("Student record updated and saved.")
            elif choice == "4":
                delete_student(input("Roll number to delete: "))
                print("Student record deleted.")
            elif choice == "5":
                students = list_students()
                if not students: print("No student records available.")
                else:
                    print("\nROLL NO\tNAME\t\tAVERAGE")
                    for student in students:
                        report = generate_report(student)
                        print(f"{student['roll_no']}\t{student['name']}\t\t{report['average']}%")
            elif choice == "6":
                student = search_student(input("Roll number for report: "))
                if student is None: raise LookupError("Student record not found.")
                show_student(student)
                print(f"Report saved to: {save_report(student)}")
            elif choice == "7":
                print(f"Reloaded {len(load_data())} record(s) from storage.")
            elif choice == "0":
                print("Thank you. Records are stored permanently. Goodbye!")
                break
            else:
                print("Invalid menu choice. Please select 0 to 7.")
        except (ValueError, LookupError, OSError) as error:
            print(f"Error: {error}")
        except (IndexError, TypeError) as error:
            print(f"Invalid input format: {error}")


if __name__ == "__main__":
    run()
