# Loading CSV files into Oracle

1. Run `01_schema.sql` in SQL Developer using your project schema.
2. For each CSV in `data/`, use SQL Developer **Import Data** (right-click target table → Import Data).
3. Load in this order: `students.csv` → `subjects.csv` → `marks.csv` → `attendance.csv`.
4. Confirm the column mapping and date/number formats. Empty `marks_obtained` values must load as NULL; `exam_status` is `AB` for absent records.
5. Run `02_grade_procedure.sql`, then `04_views.sql`, then queries in `03_analysis_queries.sql`.
6. Check row counts: 200 students, 5 subjects, 1,000 marks and 1,000 attendance rows.

For a large production feed, use SQL*Loader or an ETL staging layer rather than manual imports.
