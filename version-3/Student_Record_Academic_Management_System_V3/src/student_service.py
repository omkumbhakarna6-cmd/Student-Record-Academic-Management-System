"""Student record operations. Each function performs one clear task."""
from pathlib import Path
from .academic import calculate_average, calculate_grade, attendance_percentage, validate_student
from .storage import load_data, save_data


def search_student(roll_no):
    for student in load_data():
        if student["roll_no"].casefold() == roll_no.strip().casefold():
            return student
    return None


def add_student(roll_no, name, marks, present, total):
    records = load_data()
    if any(s["roll_no"].casefold() == roll_no.strip().casefold() for s in records):
        raise ValueError("This roll number already exists.")
    validate_student(roll_no, name, marks, present, total)
    records.append({"roll_no": roll_no.strip(), "name": name.strip(),
                    "marks": [float(m) for m in marks], "present": int(present), "total": int(total)})
    save_data(records)
    return records[-1]


def update_student(roll_no, name=None, marks=None, present=None, total=None):
    records = load_data()
    for student in records:
        if student["roll_no"].casefold() == roll_no.strip().casefold():
            new_name = student["name"] if name is None else name.strip()
            new_marks = student["marks"] if marks is None else marks
            new_present = student["present"] if present is None else present
            new_total = student["total"] if total is None else total
            validate_student(roll_no, new_name, new_marks, new_present, new_total)
            student.update({"name": new_name, "marks": [float(m) for m in new_marks],
                            "present": int(new_present), "total": int(new_total)})
            save_data(records)
            return student
    raise LookupError("Student record not found.")


def delete_student(roll_no):
    records = load_data()
    updated = [s for s in records if s["roll_no"].casefold() != roll_no.strip().casefold()]
    if len(updated) == len(records):
        raise LookupError("Student record not found.")
    save_data(updated)


def generate_report(student):
    average = calculate_average(student["marks"])
    return {"roll_no": student["roll_no"], "name": student["name"],
            "marks": student["marks"], "average": average,
            "highest": max(student["marks"]), "lowest": min(student["marks"]),
            "grade": calculate_grade(average),
            "attendance": attendance_percentage(student["present"], student["total"]),
            "present": student["present"], "total": student["total"]}


def save_report(student, reports_dir=None):
    import json
    base = Path(reports_dir) if reports_dir else Path(__file__).resolve().parent.parent / "reports"
    base.mkdir(parents=True, exist_ok=True)
    report = generate_report(student)
    safe_roll = "".join(c for c in report["roll_no"] if c.isalnum() or c in "-_ ").strip().replace(" ", "_")
    path = base / f"report_{safe_roll}.json"
    path.write_text(json.dumps(report, indent=4), encoding="utf-8")
    return path


def list_students():
    return sorted(load_data(), key=lambda student: student["roll_no"].casefold())
