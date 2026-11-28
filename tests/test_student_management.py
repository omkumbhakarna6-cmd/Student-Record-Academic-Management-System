import unittest
from student_management import StudentManagementSystem


def sample_student(roll="101", name="Asha", department="AI & ML",
                   marks=None, attendance=None):
    marks = [80, 90] if marks is None else marks
    attendance = [95, 90] if attendance is None else attendance
    return {
        "identifiers": (roll, "REG-" + roll, "15-05-2007"),
        "name": name,
        "department": department,
        "subjects": ["Python", "Mathematics"],
        "marks": marks,
        "attendance": attendance,
        "address": "Pune",
        "email": "asha@example.com",
        "clubs": ["Coding Club"]
    }


class StudentManagementTests(unittest.TestCase):
    def setUp(self):
        self.system = StudentManagementSystem()

    def test_add_and_search_student(self):
        self.system.add_student(sample_student())
        result = self.system.search_student("101")
        self.assertEqual(result["name"], "Asha")
        self.assertEqual(result["average"], 85)

    def test_duplicate_roll_number_rejected(self):
        self.system.add_student(sample_student())
        with self.assertRaises(ValueError):
            self.system.add_student(sample_student())

    def test_search_missing_student(self):
        self.assertIsNone(self.system.search_student("999"))

    def test_update_student(self):
        self.system.add_student(sample_student())
        result = self.system.update_student("101", {"name": "Asha Patil"})
        self.assertEqual(result["name"], "Asha Patil")

    def test_delete_student(self):
        self.system.add_student(sample_student())
        self.assertTrue(self.system.delete_student("101"))
        self.assertFalse(self.system.delete_student("101"))

    def test_invalid_marks_rejected(self):
        with self.assertRaises(ValueError):
            self.system.add_student(sample_student(marks=[80, 105]))

    def test_marks_and_subject_count_must_match(self):
        with self.assertRaises(ValueError):
            self.system.add_student(sample_student(marks=[80]))

    def test_attendance_boundary_values(self):
        self.system.add_student(sample_student(attendance=[0, 100]))
        self.assertEqual(self.system.count_students(), 1)

    def test_invalid_attendance_rejected(self):
        with self.assertRaises(ValueError):
            self.system.add_student(sample_student(attendance=[90, 101]))

    def test_department_filter_case_insensitive(self):
        self.system.add_student(sample_student())
        self.assertEqual(len(self.system.by_department("ai & ml")), 1)

    def test_average_and_highest_scorer(self):
        self.system.add_student(sample_student())
        self.system.add_student(sample_student("102", "Ravi", "Computer",
                                                [95, 96], [90, 90]))
        self.assertAlmostEqual(self.system.class_average(), 90.25)
        self.assertEqual(self.system.highest_scorer()["name"], "Ravi")

    def test_unique_sets(self):
        self.system.add_student(sample_student())
        self.system.add_student(sample_student("102", "Ravi", "AI & ML",
                                                [70, 80], [85, 90]))
        self.assertEqual(self.system.unique_departments(), {"AI & ML"})
        self.assertEqual(self.system.unique_subjects(), {"Python", "Mathematics"})
        self.assertEqual(self.system.unique_clubs(), {"Coding Club"})

    def test_empty_class(self):
        self.assertEqual(self.system.count_students(), 0)
        self.assertIsNone(self.system.class_average())
        self.assertIsNone(self.system.highest_scorer())


if __name__ == "__main__":
    unittest.main(verbosity=2)
