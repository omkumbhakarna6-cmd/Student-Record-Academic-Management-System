# Data Structure Selection Report

| Data structure | Properties | Application in this project | Reason |
|---|---|---|---|
| String | Ordered text, immutable | Name, department, address, email, subject labels | These fields contain text and support methods such as `strip()`, `title()`, `lower()` |
| List | Ordered, mutable, duplicates allowed | Subjects, marks, attendance, clubs and displayed student lists | Values must be traversed and updated; order must be retained |
| Tuple | Ordered, immutable | `(roll_number, registration_number, date_of_birth)` | These identifiers are treated as a fixed group in the profile |
| Set | Unordered, mutable, unique values only | Unique departments, subjects and student clubs | Automatically removes duplicate values |
| Dictionary | Key-value mapping, mutable, unique keys | Complete profile and master collection indexed by roll number | Fields have meaningful labels and a roll number provides direct lookup |

## Integrated example

A student profile is a dictionary. The `identifiers` field stores a tuple, while `subjects`, `marks`, `attendance` and `clubs` are lists. The system's main `students` dictionary stores each profile using roll number as its key. Set comprehensions produce unique departments, subjects and clubs.
