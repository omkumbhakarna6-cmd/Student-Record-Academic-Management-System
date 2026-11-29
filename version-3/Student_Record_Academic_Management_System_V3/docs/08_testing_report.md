# Testing Report

Run from the project root:
```bash
python -m unittest discover -s tests -v
```

| Test ID | Test | Expected result |
|---|---|---|
| UT-01 | Average of 70, 80, 90 | 80.0 |
| UT-02 | Grade at 80 | A |
| UT-03 | Grade below 40 | F |
| UT-04 | Attendance 18 of 20 | 90.0% |
| UT-05 | Attendance 21 of 20 | Rejected |
| UT-06 | Mark 101 | Rejected |
| MT-01 | Register and search student | Student is found |
| MT-02 | Update student name | New name is returned |
| MT-03 | Delete student | Search returns no record |
| FT-01 | Save then reload JSON | Saved record remains present |
| FT-02 | Save report card | Report JSON file exists |
| EX-01 | Duplicate roll number | ValueError |
| EX-02 | Delete unknown roll number | LookupError |
| BD-01 | Marks 0 and 100 | Accepted as valid boundaries |
| BD-02 | Marks below 0 or above 100 | Rejected |

The automated suite checks academic functions, CRUD operations, JSON persistence, report generation and expected exceptions. Add actual lab-run screenshots before final submission.
