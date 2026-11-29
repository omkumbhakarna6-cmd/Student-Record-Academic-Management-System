# Exception Handling Report

| Situation | Handling |
|---|---|
| Non-numeric marks | ValueError is caught and a readable message is shown |
| Marks below 0 or above 100 | Validation rejects the record |
| Invalid attendance | Validation rejects negative, over-total or zero-total attendance |
| Duplicate roll number | ValueError prevents duplicate registration |
| Missing student | LookupError is shown without terminating the menu |
| Missing data file | load_data() creates an empty JSON file |
| Invalid JSON | ValueError explains that the data file is malformed |
| Invalid menu choice | Program displays valid choices and repeats menu |
| Incorrect numeric input | Input conversion error is caught by the menu loop |
| File read/write problem | OSError is caught and displayed |

The main menu is inside a loop. Expected input and file errors are caught per operation, so the application can continue after the user corrects the input.
