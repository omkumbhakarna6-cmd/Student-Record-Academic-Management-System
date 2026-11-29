# Algorithm Design Report

## A. Student registration
1. Read roll number and name.
2. Read one or more marks and attendance values.
3. Load existing records.
4. If roll number already exists, display duplicate error and stop this operation.
5. Validate required fields, mark range and attendance range.
6. Create student record, append it to the list, and save JSON.
7. Display success message.

## B. Student search
1. Read roll number.
2. Load records from JSON.
3. Compare roll numbers without case sensitivity.
4. If matched, return and display the student report; otherwise display not found.

## C. Update record
1. Read roll number and find record.
2. If missing, display not found.
3. Ask for replacement values; blank input keeps existing value.
4. Validate the complete updated record.
5. Replace values and save all records.

## D. Delete record
1. Read roll number and load records.
2. Build a list excluding the matching record.
3. If list size is unchanged, report not found.
4. Otherwise save updated list and confirm deletion.

## E. Academic calculation
1. Add marks using sum().
2. Divide total by len(marks) and round to two decimals.
3. Compare average with grade thresholds.
4. Use max() and min() to find highest and lowest marks.

## F. Attendance calculation
1. Read attended and total classes.
2. Check total > 0 and 0 <= attended <= total.
3. Calculate (attended / total) * 100 and round to two decimals.

## G. Report generation
1. Receive a student record.
2. Calculate average, grade, highest, lowest and attendance percentage.
3. Display report card.
4. Save report as reports/report_ROLL.json.

## H. Save and load
- Load: open JSON file, parse list; if file is absent create an empty file; if malformed show a controlled error.
- Save: write to a temporary file and replace the data file to reduce risk of a partially written database.
