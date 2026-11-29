# Student Record and Academic Management System – Version 3

**Modular Programming and Persistent Data Management**

A menu-driven Python project that manages student records, calculates marks and grades, tracks attendance, creates report cards, and saves data permanently in JSON files.

## Student details
See [STUDENT_DETAILS.md](STUDENT_DETAILS.md). Verify these details before submission.

## Features
- Register, search, update and delete student records
- List students in roll-number order
- Validate roll numbers, marks and attendance
- Calculate average, grade, highest mark and lowest mark
- Calculate attendance percentage
- Generate and save individual report cards
- Load saved records automatically from JSON
- Handle invalid input, missing records and file errors without closing the menu

## Run
```bash
python -m src.main
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Documentation
See the `docs/` folder for functional design, algorithms, flowcharts, pseudocode, function library, file handling, exception handling, file structure and testing report.

Student records are stored in `data/students.json`; report cards are saved in `reports/`.
