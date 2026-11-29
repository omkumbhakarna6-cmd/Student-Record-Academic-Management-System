# File Handling Implementation

- Main database: data/students.json stores roll number, name, marks, attendance attended and total.
- Report cards: reports/report_ROLL.json stores calculated academic and attendance values.
- load_data() reads the JSON database at application startup and before record operations. If the database is missing, an empty JSON list is created.
- save_data() writes to a temporary file and then replaces the original file.
- New, updated and deleted records are saved immediately.
- JSON is human-readable and is part of Python's standard library; no external package is required.
