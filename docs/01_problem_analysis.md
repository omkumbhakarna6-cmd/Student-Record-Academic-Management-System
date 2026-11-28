# Problem Analysis Report

## Project
Student Record and Academic Management System – Data Organization using Python Collections.

## Objective
Store, organize, update and retrieve academic information efficiently using Python's built-in data structures.

## Inputs, outputs and processing

| Problem | Inputs | Expected output | Data required / structure | Processing |
|---|---|---|---|---|
| Add student | Roll, registration no., DOB, name, department, subjects, marks, attendance, address, email, clubs | Confirmation or duplicate/validation message | Profile dictionary; tuple identifiers; lists | Validate fields, check roll number, store profile |
| Search student | Roll number | Matching complete profile or not-found message | Dictionary keyed by roll number | Look up key and display profile |
| Update record | Roll number and new field values | Updated profile or not-found message | Dictionary and contained lists | Find record, validate changes, replace permitted fields |
| Delete record | Roll number | Deletion confirmation or not-found message | Dictionary | Remove matching key |
| Calculate average marks | Student marks / all marks | Student average or class average | Marks list | Sum marks and divide by count |
| Find highest scorer | All student marks | Student with highest average | List of profile dictionaries | Calculate averages and select maximum |
| List by department | Department name | Matching student profiles | String comparison and list result | Compare department names without case sensitivity |
| Count students | Current records | Total number of students | Dictionary | Count dictionary entries |
| Generate report | Current student records | Unique departments, subjects, clubs, class average and top student | Sets, lists and dictionaries | Aggregate information and display summary |

## Assumptions
- Roll number is unique and is used as the dictionary key.
- Each student has at least one subject.
- One mark and one attendance percentage are entered for every subject.
- Marks and attendance are numeric values from 0 to 100.
- Highest scorer means the student with the highest average marks.
- Data is kept in memory for one program session.
