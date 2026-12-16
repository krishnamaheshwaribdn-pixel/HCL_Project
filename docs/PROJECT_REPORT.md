# Student Performance and Attendance Dashboard

**Project domain:** HR and Education  
**Technology:** Python, Oracle SQL/PLSQL, Power BI  
**Dataset:** Synthetic demonstration data generated for this project (not real institutional records).
**Project repository:** https://github.com/krishnamaheshwaribdn-pixel/HCL_Project
**Originality and source declaration:** The CSV data and project report are the original work of this project. The dataset is synthetic and was generated for academic demonstration; no real institutional records or third-party report text have been copied.

## 1. Abstract
This project combines student assessment results and attendance records to give an academic department a single view of class performance. Python prepares and validates the data, Oracle stores it in related tables and applies a grade procedure, and Power BI presents class-level and student-level indicators. The dashboard is intended to help faculty identify students who may need academic support or attendance follow-up.

## 2. Problem statement
Marks and attendance are often maintained in separate files. Reviewing them manually makes it harder to identify low-attendance students, compare subject outcomes and locate students who may need support. The proposed system brings these records together and provides consistent measures for review.

## 3. Objectives
1. Merge student marks and attendance using student and subject identifiers.
2. Clean missing, duplicate and invalid records without hiding data-quality issues.
3. Calculate grades, pass rate, average marks, attendance percentage and rank.
4. Generate a low-attendance watchlist using a 75% threshold.
5. Present interactive class results and student drill-through in Power BI.

## 4. Scope and assumptions
The included dataset has 200 synthetic students, five subjects and 1,000 student-subject mark rows plus 1,000 attendance rows. One semester is represented. The 75% attendance threshold and grade bands are project assumptions for demonstration; an institution must replace them with its approved rules. An absent mark is recorded as AB and treated as not passed. For the student average, AB contributes zero so that absence is not silently excluded.

## 5. KPI definitions
- **Average marks %:** mean of subject percentages for a student or selected group; AB contributes zero in student summaries.
- **Attendance %:** total classes attended divided by total classes held, multiplied by 100. The Python student summary uses the mean of subject attendance percentages; use weighted totals if the institution requires a class-count-weighted measure.
- **Pass rate %:** passed subject records divided by all registered subject records, multiplied by 100. AB is not passed.
- **Low attendance:** attendance percentage strictly below 75%. Exactly 75% is eligible.
- **Rank:** descending student average using competition ranking; ties receive the same rank.

## 6. System workflow
1. Read source CSV files.
2. Validate keys, numeric ranges, duplicates and absent marks.
3. Merge student, subject, marks and attendance records.
4. Calculate grades and summary KPIs.
5. Load source tables into Oracle and execute the PL/SQL grade procedure.
6. Build Power BI report pages and apply department, section, semester and subject slicers.

## 7. Deliverables
- `data/`: synthetic source CSV files.
- `python/analyse.py`: reproducible cleaning and analysis script.
- `sql/`: Oracle schema, grade procedure, views and analysis queries.
- `powerbi/DAX_MEASURES.md`: model guidance, measures and report layout.
- `docs/`: project report, ER diagram and test plan.
- `outputs/`: generated analysis tables after running the Python script.

## 8. Limitations and future scope
This is a demonstration dataset, not a live student information system. The current project does not authenticate users or enforce role-based access. Future work could connect directly to an approved college database, add semester-over-semester trends, predict at-risk students using a validated model, and introduce role-based access and audit logging. Any predictive feature should be tested for bias and should support—not replace—faculty judgement.

## 9. Conclusion
The project demonstrates an end-to-end analytics workflow across Python, Oracle and Power BI. It provides a repeatable method for combining marks and attendance, identifying low-attendance records and presenting academic performance indicators.
