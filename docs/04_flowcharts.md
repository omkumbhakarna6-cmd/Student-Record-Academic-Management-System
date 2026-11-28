# Flowchart Collection

The diagrams below use Mermaid flowchart notation. GitHub can render Mermaid diagrams in Markdown. Each flowchart has Start/End terminals, process steps and decision branches.

## Add Student

```mermaid
flowchart TD
 A([START]) --> B[/Read student details/]
 B --> C{Roll number exists?}
 C -- Yes --> D[Display duplicate error]
 C -- No --> E{All details valid?}
 E -- No --> F[Display validation error]
 E -- Yes --> G[Create profile dictionary and store]
 G --> H[Display success]
 D --> I([STOP])
 F --> I
 H --> I
```

## Search Student

```mermaid
flowchart TD
 A([START]) --> B[/Read roll number/]
 B --> C{Roll number found?}
 C -- Yes --> D[Display student profile]
 C -- No --> E[Display Student Not Found]
 D --> F([STOP])
 E --> F
```

## Update Record

```mermaid
flowchart TD
 A([START]) --> B[/Read roll number/]
 B --> C{Record exists?}
 C -- No --> D[Display Student Not Found]
 C -- Yes --> E[/Read new field values/]
 E --> F{Updated profile valid?}
 F -- No --> G[Display validation error]
 F -- Yes --> H[Save updated profile]
 H --> I[Display update success]
 D --> J([STOP])
 G --> J
 I --> J
```

## Delete Record

```mermaid
flowchart TD
 A([START]) --> B[/Read roll number/]
 B --> C{Record exists?}
 C -- Yes --> D[Delete dictionary entry]
 C -- No --> E[Display Student Not Found]
 D --> F[Display deletion success]
 E --> G([STOP])
 F --> G
```

## Display Records

```mermaid
flowchart TD
 A([START]) --> B{Student collection empty?}
 B -- Yes --> C[Display No Records]
 B -- No --> D[Traverse records by roll number]
 D --> E[Display each student profile]
 C --> F([STOP])
 E --> F
```

## Calculate Average

```mermaid
flowchart TD
 A([START]) --> B[Collect marks]
 B --> C{Marks available?}
 C -- No --> D[Display Average Unavailable]
 C -- Yes --> E[Calculate sum divided by count]
 E --> F[Display average]
 D --> G([STOP])
 F --> G
```

## Generate Reports

```mermaid
flowchart TD
 A([START]) --> B[Count student records]
 B --> C[Build unique department, subject and club sets]
 C --> D[Calculate class average]
 D --> E{Any students?}
 E -- Yes --> F[Find highest average scorer]
 E -- No --> G[Set highest scorer as unavailable]
 F --> H[Display report]
 G --> H
 H --> I([STOP])
```
