# Entity relationship diagram

```mermaid
erDiagram
  STUDENTS ||--o{ MARKS : receives
  SUBJECTS ||--o{ MARKS : assessed_in
  STUDENTS ||--o{ ATTENDANCE : records
  SUBJECTS ||--o{ ATTENDANCE : tracks
  STUDENTS {
    varchar student_id PK
    varchar student_name
    varchar department
    varchar section
    number semester
    number enrollment_year
  }
  SUBJECTS {
    varchar subject_id PK
    varchar subject_name
  }
  MARKS {
    varchar student_id PK,FK
    varchar subject_id PK,FK
    number marks_obtained
    number max_marks
    varchar exam_status
    varchar grade
  }
  ATTENDANCE {
    varchar student_id PK,FK
    varchar subject_id PK,FK
    number classes_held
    number classes_attended
  }
```
