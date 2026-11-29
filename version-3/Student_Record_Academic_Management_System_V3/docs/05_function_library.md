# Function Library and Code Documentation

| Function | Module | Purpose |
|---|---|---|
| add_student() | student_service.py | Validate, add and persist a unique student |
| search_student() | student_service.py | Find one student by roll number |
| update_student() | student_service.py | Update supplied fields and persist |
| delete_student() | student_service.py | Delete an existing record |
| calculate_average() | academic.py | Calculate mean of subject marks |
| calculate_grade() | academic.py | Convert average into grade |
| attendance_percentage() | academic.py | Calculate validated attendance percentage |
| generate_report() | student_service.py | Prepare report-card data |
| save_report() | student_service.py | Write report card as JSON |
| save_data() | storage.py | Persist all student records |
| load_data() | storage.py | Load persistent records |
| list_students() | student_service.py | Return records sorted by roll number |
| read_marks() | main.py | Read and validate comma-separated marks |
| read_attendance() | main.py | Read and validate attendance input |
| run() | main.py | Run the menu loop and integrate modules |

## Built-in functions used
sum(), len(), max(), min(), sorted() and any() are used for calculations, ordering and validation.
