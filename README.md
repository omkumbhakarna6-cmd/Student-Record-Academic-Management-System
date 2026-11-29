# Student Record and Academic Management System

**Unit 2 – Data Organization using Python Collections**

> Before submission, replace the student details below with your own details.

- **Student name:** [Enter your full name]
- **Roll number / PRN:** [Enter your roll number]
- **College:** [Enter your college name]
- **Project:** Student Record and Academic Management System

## Project objective

Build a menu-driven Python application that stores, organizes, updates and retrieves student academic information using all five built-in data structures: strings, lists, tuples, sets and dictionaries.

## Main features

1. Add student records with duplicate roll-number checking.
2. Search by roll number.
3. Update student information.
4. Delete student records.
5. Display all records.
6. Calculate individual and class average marks.
7. Find the highest scorer (by average marks).
8. List students by department.
9. Count student records.
10. Generate a summary report of departments, subjects and clubs.

## Data structures used

| Structure | Use in this project |
|---|---|
| String | Name, department, address, email and text values |
| List | Student catalogue, subjects, marks, attendance and clubs |
| Tuple | Fixed identifiers: roll number, registration number and date of birth |
| Set | Unique departments, subjects and student clubs |
| Dictionary | Complete student profile and roll-number index |

The integrated record is a dictionary. Its `identifiers` value is a tuple; subjects, marks, attendance and clubs are lists. The complete collection is a dictionary indexed by roll number. Sets are generated from the stored profiles for unique values.

## Requirements

- Python 3.9 or later
- No third-party packages

## Run the application

Open a terminal in this project folder:

```bash
python main.py
```

Run the data-structure exercise programs individually:

```bash
python programs/string_programs.py
python programs/list_programs.py
python programs/tuple_programs.py
python programs/set_operations.py
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

## Data and limitations

The application keeps records in memory while it is running. Records are cleared when the program exits. Persistent database/file storage was not specified in the supplied college brief, so it has not been added.

## Project contents

- `main.py` – menu-driven user interface
- `student_management.py` – core operations and data validation
- `programs/` – separate string, list, tuple and set exercises
- `tests/` – automated test cases
- `docs/` – problem analysis, data-structure selection, algorithms, flowcharts, pseudocode, trace table, testing and integration reports

## GitHub upload

This project is published in the repository containing these files. To clone it:

```bash
git clone https://github.com/omkumbhakarna6-cmd/Student-Record-Academic-Management-System.git
cd Student-Record-Academic-Management-System
```


## Version 3 – Modular Programming and Persistent Data Management

The updated Version 3 project, prepared for the modular programming and file-handling assignment, is available in [`version-3/Student_Record_Academic_Management_System_V3/`](version-3/Student_Record_Academic_Management_System_V3/). It includes modular Python source code, JSON storage, tests, algorithms, flowcharts, pseudocode, function documentation and exception/testing reports.

Run from that project folder:

```bash
python -m src.main
python -m unittest discover -s tests -v
```
