# Flowchart Collection

The following Mermaid flowcharts can be viewed in GitHub Markdown preview or any Mermaid editor.

## Student registration
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll, name, marks, attendance/]
 B --> C[Load student records]
 C --> D{Roll already exists?}
 D -- Yes --> E[Show duplicate error]
 D -- No --> F{Inputs valid?}
 F -- No --> G[Show validation error]
 F -- Yes --> H[Append new student]
 H --> I[Save JSON file]
 I --> J[Show success]
 E --> K([Return to menu])
 G --> K
 J --> K
```

## Student search
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Load records]
 C --> D{Matching record?}
 D -- Yes --> E[Calculate and display report]
 D -- No --> F[Display not found]
 E --> G([Return to menu])
 F --> G
```

## Update record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Search record]
 C --> D{Found?}
 D -- No --> E[Show not found]
 D -- Yes --> F[/Enter changed fields; blank keeps old/]
 F --> G{Updated data valid?}
 G -- No --> H[Show error]
 G -- Yes --> I[Update record and save JSON]
 E --> J([Return to menu])
 H --> J
 I --> J
```

## Delete record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Load records and filter]
 C --> D{Record removed?}
 D -- No --> E[Show not found]
 D -- Yes --> F[Save updated records]
 E --> G([Return to menu])
 F --> G
```

## Save data
```mermaid
flowchart TD
 A([Start]) --> B[Prepare updated record list]
 B --> C[Write temporary JSON file]
 C --> D[Replace main JSON file]
 D --> E([Saved])
```

## Load data
```mermaid
flowchart TD
 A([Start]) --> B{Data file exists?}
 B -- No --> C[Create empty JSON list]
 B -- Yes --> D[Read and parse JSON]
 D --> E{Valid JSON list?}
 E -- No --> F[Raise controlled data error]
 E -- Yes --> G[Return records]
 C --> G
```

## Generate report card
```mermaid
flowchart TD
 A([Start]) --> B[Receive student record]
 B --> C[Calculate average, max and min]
 C --> D[Assign grade]
 D --> E[Calculate attendance percentage]
 E --> F[Display report card]
 F --> G[Save report JSON]
 G --> H([Return to menu])
```
