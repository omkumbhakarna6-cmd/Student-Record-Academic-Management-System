# Pseudocode Document

## ADD_STUDENT
```text
INPUT roll_no, name, marks, present, total
records = LOAD_DATA()
IF roll_no exists in records THEN
    DISPLAY duplicate error
ELSE IF required fields or marks or attendance are invalid THEN
    DISPLAY validation error
ELSE
    CREATE student dictionary
    APPEND student to records
    SAVE_DATA(records)
    DISPLAY success
END IF
```

## SEARCH_STUDENT
```text
INPUT roll_no
records = LOAD_DATA()
FOR each student in records
    IF student.roll_no matches roll_no ignoring case THEN
        RETURN student
    END IF
END FOR
RETURN NOT_FOUND
```

## UPDATE_STUDENT
```text
INPUT roll_no and optional new values
student = SEARCH_STUDENT(roll_no)
IF student not found THEN RAISE not-found error
REPLACE only supplied values
VALIDATE complete updated record
SAVE_DATA(records)
DISPLAY updated
```

## DELETE_STUDENT
```text
INPUT roll_no
records = LOAD_DATA()
new_records = records excluding matching roll_no
IF length(new_records) equals length(records) THEN
    RAISE not-found error
ELSE
    SAVE_DATA(new_records)
END IF
```

## CALCULATE_AVERAGE_AND_GRADE
```text
average = SUM(marks) / LENGTH(marks)
IF average >= 90 grade = A+
ELSE IF average >= 80 grade = A
ELSE IF average >= 70 grade = B
ELSE IF average >= 60 grade = C
ELSE IF average >= 50 grade = D
ELSE IF average >= 40 grade = E
ELSE grade = F
RETURN average, grade
```

## GENERATE_REPORT
```text
average = CALCULATE_AVERAGE(marks)
highest = MAX(marks)
lowest = MIN(marks)
grade = CALCULATE_GRADE(average)
attendance = present / total * 100
DISPLAY report fields
SAVE report to reports folder
```

## SAVE_DATA / LOAD_DATA
```text
SAVE_DATA(records): write records to temporary JSON; replace main JSON file
LOAD_DATA(): if file missing create empty list; otherwise parse JSON and return list
```
