# Program Testing Report

## Test environment
- Python 3.9+
- Standard library `unittest`
- No external packages

## Test cases

| ID | Test | Input / condition | Expected result |
|---|---|---|---|
| T01 | Add and search | Valid student profile | Profile found and average calculated |
| T02 | Duplicate roll | Add same roll twice | Duplicate rejected |
| T03 | Missing search | Search unknown roll | Returns no record |
| T04 | Update | Change student's name | New name stored |
| T05 | Delete | Delete existing roll | Record removed |
| T06 | Invalid marks | Mark 105 | Rejected |
| T07 | Mismatched subject/mark count | Two subjects, one mark | Rejected |
| T08 | Attendance boundaries | Attendance 0 and 100 | Accepted |
| T09 | Invalid attendance | Attendance 101 | Rejected |
| T10 | Department filter | Search using different letter case | Matching student returned |
| T11 | Average and highest scorer | Two student profiles | Class average and top average student correct |
| T12 | Unique sets | Repeated department/subject/club values | Duplicates removed |
| T13 | Empty class | No student records | Count 0; average and highest scorer unavailable |

## Dry-run trace table: Add Student

| Step | Action | Result |
|---|---|---|
| 1 | Start with empty `students` dictionary | `{}` |
| 2 | Read roll `101`, name `Asha`, marks `[80, 90]` | Input captured |
| 3 | Pack identifiers | `("101", "REG-101", "15-05-2007")` |
| 4 | Check whether roll `101` exists | False |
| 5 | Validate fields and mark/subject/attendance counts | Valid |
| 6 | Store profile under key `"101"` | One dictionary entry |
| 7 | Calculate average | `85.0` |

## Observations
- Duplicate roll numbers are rejected.
- Invalid marks and attendance are rejected.
- Empty-class average is reported as unavailable rather than causing division by zero.
- Department search is case-insensitive.
- Data is session-only and is cleared when the application exits.
