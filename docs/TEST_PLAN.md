# Test plan and acceptance criteria

| Test | Scenario | Expected result |
|---|---|---|
| T01 | Student and subject keys | No duplicate primary keys |
| T02 | Absent mark | Grade is AB; treated as not passed |
| T03 | Attendance below 75% | Appears in low-attendance output |
| T04 | Attendance = 75% | Marked Eligible (threshold is inclusive) |
| T05 | Attendance attended > held | Rejected by Oracle constraint / Python quality filter |
| T06 | Mark below 0 or above max | Rejected or flagged as invalid |
| T07 | Equal student averages | Rank method min gives same rank to ties |
| T08 | Subject pass rate | SQL and Python pass counts reconcile |
| T09 | Missing mark | Does not silently become a passing score |
| T10 | Source-to-output row counts | 200 students; 1,000 student-subject records |

## Acceptance criteria
- Grade procedure assigns grades for every mark record, including AB.
- Python produces student summary, low-attendance list, subject performance and data-quality report.
- The low-attendance list contains only subject records below 75%.
- Student rank supports ties.
- Dashboard includes at least four KPIs, three slicers, a low-attendance view and a topper view.
- SQL and Python results should reconcile when the same absent-mark and threshold rules are applied.

## Manual verification
Choose 20 student IDs from `students.csv`. Recalculate each subject grade and attendance percentage with a calculator, then compare with `student_subject_detail.csv`. Record the checked IDs and results in the submission log. The project does not claim a manual verification was performed until the student actually completes and signs this check.
