"""Core logic for the Student Record and Academic Management System.

The application uses:
- dictionary: one complete student profile, indexed by roll number
- list: student records, subjects, marks and attendance
- tuple: fixed identifiers (roll number, registration number, date of birth)
- set: unique departments, subjects and student clubs
- string: names, department, address, email and other text
"""


class StudentManagementSystem:
    """Store and manage student profiles in memory."""

    def __init__(self):
        self.students = {}  # roll number -> complete student dictionary

    @staticmethod
    def _clean_text(value, field):
        value = str(value).strip()
        if not value:
            raise ValueError(f"{field} cannot be empty.")
        return value

    @staticmethod
    def _validate_marks(marks):
        if not isinstance(marks, list) or not marks:
            raise ValueError("Enter at least one mark.")
        for mark in marks:
            if isinstance(mark, bool) or not isinstance(mark, (int, float)):
                raise ValueError("Marks must be numbers.")
            if not 0 <= mark <= 100:
                raise ValueError("Each mark must be between 0 and 100.")

    @staticmethod
    def _validate_attendance(attendance):
        if not isinstance(attendance, list) or not attendance:
            raise ValueError("Enter attendance percentages for at least one subject.")
        for value in attendance:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError("Attendance values must be numbers.")
            if not 0 <= value <= 100:
                raise ValueError("Attendance must be between 0 and 100.")

    @classmethod
    def _validate_student(cls, student):
        required = {
            "identifiers", "name", "department", "subjects", "marks",
            "attendance", "address", "email", "clubs"
        }
        missing = required - set(student)
        if missing:
            raise ValueError("Missing fields: " + ", ".join(sorted(missing)))

        identifiers = student["identifiers"]
        if not isinstance(identifiers, tuple) or len(identifiers) != 3:
            raise ValueError("Identifiers must be a tuple: (roll, registration, DOB).")
        for value, label in zip(identifiers, ("Roll number", "Registration number", "Date of birth")):
            cls._clean_text(value, label)

        for field in ("name", "department", "address", "email"):
            cls._clean_text(student[field], field.title())

        if not isinstance(student["subjects"], list) or not student["subjects"]:
            raise ValueError("Enter at least one subject.")
        if any(not str(subject).strip() for subject in student["subjects"]):
            raise ValueError("Subject names cannot be empty.")
        cls._validate_marks(student["marks"])
        cls._validate_attendance(student["attendance"])
        if len(student["subjects"]) != len(student["marks"]):
            raise ValueError("Enter exactly one mark for each subject.")
        if len(student["subjects"]) != len(student["attendance"]):
            raise ValueError("Enter exactly one attendance value for each subject.")
        if not isinstance(student["clubs"], list):
            raise ValueError("Clubs must be entered as a list.")

    @staticmethod
    def _copy_with_average(student):
        """Return a safe copy and calculate the student's average marks."""
        record = dict(student)
        record["identifiers"] = tuple(student["identifiers"])
        record["subjects"] = list(student["subjects"])
        record["marks"] = list(student["marks"])
        record["attendance"] = list(student["attendance"])
        record["clubs"] = list(student["clubs"])
        record["average"] = sum(record["marks"]) / len(record["marks"])
        return record

    def add_student(self, student):
        """Add a student if the roll number is unique."""
        self._validate_student(student)
        roll = str(student["identifiers"][0]).strip()
        if roll in self.students:
            raise ValueError("A student with this roll number already exists.")

        record = self._copy_with_average(student)
        record["identifiers"] = (
            roll,
            str(student["identifiers"][1]).strip(),
            str(student["identifiers"][2]).strip()
        )
        for field in ("name", "department", "address", "email"):
            record[field] = str(record[field]).strip()
        record["subjects"] = [str(item).strip().title() for item in record["subjects"]]
        record["clubs"] = [str(item).strip().title() for item in record["clubs"] if str(item).strip()]
        self.students[roll] = record
        return self._copy_with_average(record)

    def search_student(self, roll_number):
        """Find a student by roll number; return None if absent."""
        roll = str(roll_number).strip()
        student = self.students.get(roll)
        return self._copy_with_average(student) if student else None

    def update_student(self, roll_number, updates):
        """Update allowed profile fields without changing the fixed identifiers."""
        roll = str(roll_number).strip()
        if roll not in self.students:
            raise ValueError("Student not found.")
        allowed = {"name", "department", "subjects", "marks", "attendance",
                   "address", "email", "clubs"}
        if not isinstance(updates, dict) or not set(updates).issubset(allowed):
            raise ValueError("Invalid update field.")
        candidate = dict(self.students[roll])
        candidate.update(updates)
        self._validate_student(candidate)
        for field in ("name", "department", "address", "email"):
            candidate[field] = str(candidate[field]).strip()
        candidate["subjects"] = [str(item).strip().title() for item in candidate["subjects"]]
        candidate["clubs"] = [str(item).strip().title() for item in candidate["clubs"] if str(item).strip()]
        self.students[roll] = candidate
        return self.search_student(roll)

    def delete_student(self, roll_number):
        """Delete a student; return True only when a record existed."""
        return self.students.pop(str(roll_number).strip(), None) is not None

    def list_students(self):
        """Return all records sorted by roll number."""
        return [self.search_student(roll) for roll in sorted(self.students)]

    def student_average(self, roll_number):
        student = self.search_student(roll_number)
        return student["average"] if student else None

    def class_average(self):
        """Calculate the average of all marks across all students."""
        all_marks = [mark for student in self.students.values() for mark in student["marks"]]
        return sum(all_marks) / len(all_marks) if all_marks else None

    def highest_scorer(self):
        """Return the student with the highest average marks."""
        if not self.students:
            return None
        return max(self.list_students(), key=lambda item: item["average"])

    def by_department(self, department):
        """Return students belonging to a department (case-insensitive)."""
        wanted = str(department).strip().casefold()
        return [self.search_student(roll) for roll, student in self.students.items()
                if student["department"].casefold() == wanted]

    def count_students(self):
        return len(self.students)

    def unique_departments(self):
        return {student["department"] for student in self.students.values()}

    def unique_subjects(self):
        return {subject for student in self.students.values() for subject in student["subjects"]}

    def unique_clubs(self):
        return {club for student in self.students.values() for club in student["clubs"]}

    def generate_report(self):
        """Build summary values using the integrated collections."""
        return {
            "total_students": self.count_students(),
            "departments": self.unique_departments(),
            "subjects": self.unique_subjects(),
            "clubs": self.unique_clubs(),
            "class_average": self.class_average(),
            "highest_scorer": self.highest_scorer()
        }
