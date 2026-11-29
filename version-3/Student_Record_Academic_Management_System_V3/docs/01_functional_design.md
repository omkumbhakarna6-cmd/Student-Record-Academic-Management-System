# Functional Design Document

## 1. Purpose
The Student Record and Academic Management System (Version 3) is a menu-driven Python application that registers, searches, updates and deletes student records. It calculates academic performance and attendance, creates report cards, and stores data permanently in JSON files.

## 2. Users and scope
The intended user is a student or lab evaluator operating the program through a terminal. The application supports one local data file and one report file per student. It is an educational project, not a multi-user production database.

## 3. Inputs and validation
- Roll number: required and unique (case-insensitive comparison).
- Name: required.
- Subject marks: one or more numeric values from 0 through 100.
- Attendance: whole-number classes attended and total classes; total must be positive and attended cannot exceed total.
- Menu: options 0 through 7 only.

## 4. Functional requirements
1. Register a student and save the record.
2. Search by roll number and display a report.
3. Update name, marks and/or attendance.
4. Delete an existing record.
5. List records sorted by roll number.
6. Calculate average, highest mark, lowest mark, grade and attendance percentage; save report card JSON.
7. Load previous records at startup and allow explicit reload.
8. Continue running after invalid input or missing-record errors.

## 5. Grade scale
A+ 90-100; A 80-89.99; B 70-79.99; C 60-69.99; D 50-59.99; E 40-49.99; F below 40.

## 6. Non-functional requirements
Readable modular code, reusable functions, clear error messages, UTF-8 JSON storage, and no third-party package dependency.
