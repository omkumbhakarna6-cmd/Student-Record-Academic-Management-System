# Dictionary-Based Student Record Management

The integrated `StudentManagementSystem` stores profiles in a master dictionary:

```python
students = {
    "101": {
        "identifiers": ("101", "REG-101", "15-05-2007"),
        "name": "Asha",
        "department": "AI & ML",
        "subjects": ["Python", "Mathematics"],
        "marks": [80, 90],
        "attendance": [95, 90],
        "address": "Pune",
        "email": "asha@example.com",
        "clubs": ["Coding Club"]
    }
}
```

A profile is retrieved by roll number. The program supports adding, searching, updating, deleting, displaying and reporting student information.
