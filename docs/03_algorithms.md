# Algorithm Design Document

## 1. Add Student
1. Start.
2. Read all student details.
3. Pack roll number, registration number and date of birth into a tuple.
4. Check whether the roll number already exists.
5. Validate required text, lists, marks and attendance.
6. If duplicate or invalid, display an error; otherwise store the profile dictionary.
7. Display confirmation and stop.

## 2. Search Student
1. Start and read roll number.
2. Search the master dictionary using the roll number.
3. If found, display the profile; otherwise display not found.
4. Stop.

## 3. Update Record
1. Read roll number.
2. Search for the student.
3. If absent, display not found and stop.
4. Read permitted new values.
5. Combine changes with the old record.
6. Validate the complete updated profile.
7. Save the updated profile and display confirmation.

## 4. Delete Record
1. Read roll number.
2. Check whether it exists.
3. If present, remove its dictionary entry and confirm.
4. Otherwise display not found.
5. Stop.

## 5. Display Records
1. Check whether the student dictionary is empty.
2. If empty, display a message.
3. Otherwise traverse records in roll-number order.
4. Display every profile and calculated average.
5. Stop.

## 6. Calculate Average
1. Select the requested student or all students.
2. Collect the relevant marks.
3. If no marks exist, display that the average is unavailable.
4. Otherwise calculate sum of marks divided by number of marks.
5. Display the result.

## 7. Find Highest Scorer
1. Check whether records exist.
2. If empty, display no records.
3. Calculate each student's average marks.
4. Select the student with the maximum average.
5. Display the profile and stop.

## 8. List by Department
1. Read department name.
2. Traverse all student profiles.
3. Compare department names without case sensitivity.
4. Display matching profiles.
5. If there are no matches, display a not-found message.

## 9. Count Students
1. Count the entries in the master dictionary.
2. Display the total.
3. Stop.

## 10. Generate Report
1. Count student records.
2. Create sets of unique departments, subjects and clubs.
3. Calculate class average.
4. Find the student with the highest average.
5. Display all summary values.
6. Stop.
