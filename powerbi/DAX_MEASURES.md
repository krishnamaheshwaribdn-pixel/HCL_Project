# Power BI model and DAX measures

Import `student_summary.csv`, `student_subject_detail.csv`, `low_attendance_list.csv`, and `subject_performance.csv` from the Python `outputs` folder. For a fully relational model, alternatively import the four source CSVs and create one-to-many relationships from Students and Subjects to Marks and Attendance using IDs. Avoid a many-to-many relationship.

Recommended relationships:
- Students[student_id] 1 → * Marks[student_id]
- Subjects[subject_id] 1 → * Marks[subject_id]
- Students[student_id] 1 → * Attendance[student_id]
- Subjects[subject_id] 1 → * Attendance[subject_id]

If you import the Python output files, use `student_summary` for student-level visuals and `student_subject_detail` for subject-level drill-through.

```DAX
Total Students = DISTINCTCOUNT(students[student_id])

Average Marks % = AVERAGE(student_subject_detail[score_for_average])

Average Attendance % = AVERAGE(student_subject_detail[attendance_pct])

Pass Records = CALCULATE(COUNTROWS(student_subject_detail), student_subject_detail[pass_flag] = TRUE())

Pass Rate % = DIVIDE([Pass Records], COUNTROWS(student_subject_detail), 0) * 100

Low Attendance Records = CALCULATE(COUNTROWS(student_subject_detail), student_subject_detail[attendance_pct] < 75)

Students Below Attendance Threshold =
CALCULATE(DISTINCTCOUNT(student_subject_detail[student_id]), student_subject_detail[attendance_pct] < 75)

Topper Average =
MAXX(ALL(student_summary), student_summary[average_marks])
```

> DAX table/column names may need adjustment to match the names Power BI assigns during import. The measures assume the imported Python output column names shown above.

## Page 1 — Class Overview
- KPI cards: Total Students, Average Marks %, Average Attendance %, Pass Rate %.
- Clustered column: average marks by subject.
- Bar chart: pass rate by department.
- Donut: attendance status (Eligible / Low Attendance).
- Slicers: department, section, semester, subject.

## Page 2 — Student Performance
- Table: student ID, name, department, average marks, subjects passed, rank.
- Bar chart: top 10 students by average marks.
- Drill-through page filtered by student ID with subject marks and attendance.

## Page 3 — Attendance Watchlist
- Table: student ID, name, subject, attendance %, classes attended, classes held.
- Conditional formatting: highlight attendance below 75%.
- Column chart: average attendance by subject and department.

## Design notes
Use a restrained navy/teal palette, consistent number formatting, clear chart titles and meaningful tooltips. Show the 75% attendance threshold in chart reference lines. Do not display personal data beyond the synthetic student IDs/names in this project.
