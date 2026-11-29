import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from src.academic import calculate_average, calculate_grade, attendance_percentage, validate_student
from src.student_service import add_student, search_student, update_student, delete_student, generate_report, save_report
from src import storage

class AcademicTests(unittest.TestCase):
    def test_average_and_grade(self):
        self.assertEqual(calculate_average([70, 80, 90]), 80.0)
        self.assertEqual(calculate_grade(80), "A")
        self.assertEqual(calculate_grade(39), "F")
    def test_attendance(self):
        self.assertEqual(attendance_percentage(18, 20), 90.0)
        with self.assertRaises(ValueError): attendance_percentage(21, 20)
    def test_invalid_marks(self):
        with self.assertRaises(ValueError): validate_student("1", "A", [101], 5, 10)

class RecordTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.file = Path(self.temp.name) / "students.json"
        self.patch = patch.object(storage, "DATA_FILE", self.file)
        self.patch.start()
        storage.save_data([])
    def tearDown(self):
        self.patch.stop(); self.temp.cleanup()
    def test_crud_and_persistence(self):
        add_student("01", "Asha", [80, 90], 18, 20)
        self.assertEqual(search_student("01")["name"], "Asha")
        update_student("01", name="Asha Patil")
        self.assertEqual(search_student("01")["name"], "Asha Patil")
        self.assertEqual(len(json.loads(self.file.read_text())), 1)
        delete_student("01")
        self.assertIsNone(search_student("01"))
    def test_duplicate_and_missing_record(self):
        add_student("2", "Ravi", [65], 8, 10)
        with self.assertRaises(ValueError): add_student("2", "Duplicate", [60], 8, 10)
        with self.assertRaises(LookupError): delete_student("999")
    def test_report(self):
        student = add_student("3", "Mina", [70, 80, 90], 9, 10)
        report = generate_report(student)
        self.assertEqual(report["average"], 80.0)
        self.assertEqual(report["attendance"], 90.0)
        path = save_report(student, Path(self.temp.name) / "reports")
        self.assertTrue(path.exists())

if __name__ == "__main__": unittest.main()
