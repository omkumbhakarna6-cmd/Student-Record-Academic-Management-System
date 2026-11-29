"""Academic calculations and validation helpers."""


def calculate_average(marks):
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)


def calculate_grade(average):
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90: return "A+"
    if average >= 80: return "A"
    if average >= 70: return "B"
    if average >= 60: return "C"
    if average >= 50: return "D"
    if average >= 40: return "E"
    return "F"


def attendance_percentage(present, total):
    if total <= 0 or present < 0 or present > total:
        raise ValueError("Attendance must satisfy 0 <= present <= total and total > 0.")
    return round((present / total) * 100, 2)


def validate_student(roll_no, name, marks, present, total):
    if not roll_no.strip():
        raise ValueError("Roll number cannot be empty.")
    if not name.strip():
        raise ValueError("Student name cannot be empty.")
    if not marks:
        raise ValueError("Enter marks for at least one subject.")
    if any(not isinstance(mark, (int, float)) or mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Every subject mark must be between 0 and 100.")
    attendance_percentage(present, total)
