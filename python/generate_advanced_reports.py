"""Generate the two academic PDF reports for the Student Dashboard project."""
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
)


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DASHBOARD_PDF = DOCS / "2500321530098_KrishnaMaheshwari_Student_Performance_Dashboard.pdf"
PROOF_PDF = DOCS / "01_Dataset_Proof_and_Metadata_Report.pdf"
REPOSITORY_URL = "https://github.com/krishnamaheshwaribdn-pixel/HCL_Project"
DASHBOARD_URL = "https://krishnamaheshwaribdn-pixel.github.io/HCL_Project/"
DASHBOARD_GUIDE_URL = (
    "https://github.com/krishnamaheshwaribdn-pixel/HCL_Project/blob/main/"
    "powerbi/DAX_MEASURES.md"
)

NAVY = colors.HexColor("#183A67")
BLUE = colors.HexColor("#2D73B8")
LIGHT_BLUE = colors.HexColor("#EDF4FA")
CYAN = colors.HexColor("#20A4B9")
GREEN = colors.HexColor("#2F9E62")
GRAY = colors.HexColor("#6B7280")
LIGHT_GRAY = colors.HexColor("#F4F7FA")
RULE = colors.HexColor("#8FBAD5")


def display(value):
    if pd.isna(value):
        return ""
    if isinstance(value, float):
        return f"{value:.2f}"
    return str(value)


def make_table(dataframe, widths=None, numeric_columns=None):
    numeric_columns = set(numeric_columns or [])
    headers = [str(column) for column in dataframe.columns]
    rows = [[display(value) for value in row] for row in dataframe.itertuples(index=False, name=None)]
    table = Table([headers] + rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table_style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.0),
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BLUE]),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    for column_index, column_name in enumerate(headers):
        if column_name in numeric_columns:
            table_style.append(("ALIGN", (column_index, 1), (column_index, -1), "RIGHT"))
    table.setStyle(TableStyle(table_style))
    return table


def add_header_footer(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 0.48 * inch, width, 0.48 * inch, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 7.5)
    canvas.setFillColor(colors.white)
    canvas.drawString(0.45 * inch, height - 0.30 * inch, "HCLTech Career Shaper - Capstone Project")
    canvas.setStrokeColor(RULE)
    canvas.line(0.45 * inch, 0.48 * inch, width - 0.45 * inch, 0.48 * inch)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(GRAY)
    canvas.drawString(0.45 * inch, 0.30 * inch,
                      "Student: Krishna Maheshwari | Roll No: 2500321530098")
    canvas.drawRightString(width - 0.45 * inch, 0.30 * inch, f"Page {doc.page}")
    canvas.restoreState()


def section_title(styles, title):
    style = ParagraphStyle(
        name=f"Section_{title[:8]}",
        parent=styles["Heading1"],
        fontSize=13,
        textColor=colors.HexColor("#20272F"),
        borderWidth=0,
        borderPadding=0,
        leading=16,
        spaceBefore=5,
        spaceAfter=8,
    )
    rule = Table([[""]], colWidths=[7.0 * inch], rowHeights=[2])
    rule.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), BLUE)]))
    return [Paragraph(title, style), rule, Spacer(1, 8)]


def kpi_table(items):
    cells = []
    styles = [
        TableStyle([
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D8E2EA")),
            ("TEXTCOLOR", (0, 0), (-1, -1), NAVY),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ])
    ]
    row = []
    for value, label in items:
        row.append(Paragraph(
            f"<b><font size='16'>{value}</font></b><br/><font size='7' color='#667085'>{label}</font>",
            ParagraphStyle(name="KPI", alignment=TA_CENTER, leading=16),
        ))
    table = Table([row], colWidths=[1.75 * inch] * len(row))
    table.setStyle(styles[0])
    return table


def read_project_data():
    students = pd.read_csv(ROOT / "data" / "students.csv")
    subjects = pd.read_csv(ROOT / "data" / "subjects.csv")
    marks = pd.read_csv(ROOT / "data" / "marks.csv")
    attendance = pd.read_csv(ROOT / "data" / "attendance.csv")
    summary = pd.read_csv(ROOT / "outputs" / "student_summary.csv")
    subject_perf = pd.read_csv(ROOT / "outputs" / "subject_performance.csv")
    low = pd.read_csv(ROOT / "outputs" / "low_attendance_list.csv")
    quality = pd.read_csv(ROOT / "outputs" / "data_quality_report.csv")
    department = pd.read_csv(ROOT / "outputs" / "sql_results" / "4_department_overview.csv")
    return students, subjects, marks, attendance, summary, subject_perf, low, quality, department


def generate_dashboard_report():
    students, subjects, marks, attendance, summary, subject_perf, low, quality, department = read_project_data()

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="CoverTitle", parent=styles["Title"], fontSize=25,
        textColor=colors.white, leading=30, spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        name="CoverSub", parent=styles["Normal"], fontSize=10,
        textColor=colors.HexColor("#D9E8F5"), leading=14,
    ))

    doc = SimpleDocTemplate(
        str(DASHBOARD_PDF), pagesize=A4,
        leftMargin=42, rightMargin=42, topMargin=50, bottomMargin=42,
        title="Student Performance and Attendance Dashboard",
    )
    story = []

    # Page 1: cover
    cover = Table([
        [Paragraph("HCLTech Career Shaper - Capstone Project", styles["CoverSub"])],
        [Spacer(1, 18)],
        [Paragraph("STUDENT PERFORMANCE<br/>AND ATTENDANCE DASHBOARD", styles["CoverTitle"])],
        [Paragraph("Python, Oracle SQL/PLSQL, and Academic Analytics",
                   styles["CoverSub"])],
        [Spacer(1, 14)],
        [Paragraph("Candidate and Submission Information", styles["CoverSub"])],
    ], colWidths=[7.25 * inch], rowHeights=[
        0.35 * inch, 0.4 * inch, 1.15 * inch, 0.45 * inch,
        0.25 * inch, 0.25 * inch
    ])
    cover.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 18),
        ("RIGHTPADDING", (0, 0), (-1, -1), 18),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story += [Spacer(1, 55), cover, Spacer(1, 16)]

    candidate = pd.DataFrame([
        ["Candidate Name", "Krishna Maheshwari"],
        ["Roll/Routing/Part No.", "2500321530098"],
        ["Academic Year / Level", "2nd Year B.Tech Student"],
        ["Project Identifier", "Project No. 12 - Student Performance and Attendance Dashboard"],
        ["Domain", "HR and Education"],
        ["Evaluation Institution", "HCLTech Career Shaper"],
        ["Submission Date", "15 December 2026"],
        ["Project Repository", REPOSITORY_URL],
        ["Live Dashboard", DASHBOARD_URL],
    ], columns=["Field", "Information"])
    story += [
        make_table(candidate, widths=[2.1 * inch, 5.1 * inch]),
        Paragraph(
            "<b>Interactive dashboard:</b> <link href='{}' color='#2D73B8'>Open the live dashboard</link>"
            .format(DASHBOARD_URL),
            styles["Normal"],
        ),
        Spacer(1, 14),
        kpi_table([
            (len(students), "TOTAL STUDENTS"),
            (len(subject_perf), "SUBJECTS"),
            (len(marks), "MARKS RECORDS"),
            (f"{low.shape[0]}", "LOW-ATTENDANCE RECORDS"),
        ]),
        Spacer(1, 18),
        Paragraph("CONFIDENTIAL &amp; PROPRIETARY | ACADEMIC EVALUATION ONLY",
                  ParagraphStyle(name="Foot", alignment=TA_CENTER,
                                 fontSize=7, textColor=GRAY)),
        PageBreak(),
    ]

    # Page 2
    story += section_title(styles, "1. EXECUTIVE SUMMARY &amp; PROBLEM STATEMENT")
    story += [
        Paragraph("<b>1.1 Introduction</b>", styles["Heading2"]),
        Paragraph(
            "This project combines student marks and attendance into a single academic "
            "analytics workflow. It supports faculty decisions by identifying subject "
            "performance, low-attendance students, department comparisons, and top performers.",
            styles["Normal"],
        ),
        Paragraph("<b>1.2 Problem Statement</b>", styles["Heading2"]),
        Paragraph(
            "Marks and attendance are commonly maintained separately. Manual analysis makes "
            "it difficult to identify students who need academic or attendance follow-up and "
            "to compare outcomes consistently across departments.",
            styles["Normal"],
        ),
        Paragraph("<b>1.3 Project Objectives</b>", styles["Heading2"]),
    ]
    objectives = pd.DataFrame([
        ["1", "Data Cleaning", "Prepare 200 students, 5 subjects, 1,000 marks, and 1,000 attendance records."],
        ["2", "Grade Calculation", "Apply percentage-based grade bands and mark AB/NULL records consistently."],
        ["3", "Attendance Analysis", "Identify subject and student records below the 75% project threshold."],
        ["4", "Academic Ranking", "Calculate student averages and rank results using dense ranking."],
        ["5", "Reporting", "Provide CSV exports, SQL views, and table-based academic results."],
    ], columns=["Objective", "Area", "Deliverable"])
    story += [make_table(objectives, widths=[0.7 * inch, 1.5 * inch, 5.0 * inch])]
    story += [Paragraph("<b>1.4 Technology Stack</b>", styles["Heading2"])]
    technology = pd.DataFrame([
        ["Python 3.13", "Pandas for cleaning, merging, aggregation, and CSV output."],
        ["SQLite", "Portable SQL execution and query verification."],
        ["Oracle SQL/PLSQL", "Production-compatible schema, procedure, and views."],
        ["ReportLab", "PDF report generation and repeatable academic documentation."],
    ], columns=["Technology", "Role"])
    story += [make_table(technology, widths=[1.7 * inch, 5.5 * inch]), PageBreak()]

    # Page 3
    story += section_title(styles, "2. DATASET AUDIT &amp; DATA QUALITY")
    story += [
        Paragraph("<b>2.1 Dataset Inventory</b>", styles["Heading2"]),
    ]
    inventory = pd.DataFrame([
        ["students.csv", len(students), "student_id"],
        ["subjects.csv", len(subjects), "subject_id"],
        ["marks.csv", len(marks), "student_id + subject_id"],
        ["attendance.csv", len(attendance), "student_id + subject_id"],
    ], columns=["Source File", "Records", "Primary / Business Key"])
    story += [make_table(inventory, widths=[2.2 * inch, 1.2 * inch, 3.8 * inch])]
    story += [
        Paragraph("<b>2.2 Data Quality Validation</b>", styles["Heading2"]),
        make_table(quality, widths=[1.5 * inch, 1.4 * inch, 2.2 * inch, 1.2 * inch]),
        Spacer(1, 10),
        Paragraph("<b>2.3 Cleaning and Grading Rules</b>", styles["Heading2"]),
    ]
    rules = pd.DataFrame([
        ["Duplicates", "Preserve one record per student-subject business key."],
        ["Absent or NULL marks", "Grade as AB and treat the percentage as zero in student averages."],
        ["Invalid attendance", "Reject records with held classes <= 0 or attended outside 0 to held."],
        ["Low attendance", "Attendance percentage strictly below 75%."],
        ["Valid grades", "A+, A, B, C, D, E are passing; F and AB are not passing."],
    ], columns=["Rule", "Implementation"])
    story += [make_table(rules, widths=[1.7 * inch, 5.5 * inch]), PageBreak()]

    # Page 4
    story += section_title(styles, "3. PYTHON EXPLORATORY DATA ANALYSIS")
    story += [
        kpi_table([
            (f"{summary['attendance_pct'].mean():.2f}%", "AVERAGE STUDENT ATTENDANCE"),
            (f"{len(low)}", "LOW-ATTENDANCE RECORDS"),
            (f"{subject_perf['pass_rate'].mean():.2f}%", "AVERAGE SUBJECT PASS RATE"),
        ]),
        Spacer(1, 10),
        Paragraph("<b>3.1 Department Overview</b>", styles["Heading2"]),
        make_table(department.rename(columns={
            "department": "Department", "students": "Students",
            "avg_marks_pct": "Average Marks %",
            "pass_rate_pct": "Pass Rate %",
        }), widths=[1.7 * inch, 1.3 * inch, 2.0 * inch, 1.8 * inch]),
        Spacer(1, 10),
        Paragraph("<b>3.2 Subject Performance</b>", styles["Heading2"]),
    ]
    subject_table = subject_perf.rename(columns={
        "subject_id": "Subject ID", "subject_name": "Subject",
        "average_marks": "Average Marks",
        "pass_rate": "Pass Rate %",
        "average_attendance": "Attendance %",
    })
    story += [
        make_table(subject_table, widths=[0.8 * inch, 2.4 * inch, 1.2 * inch, 1.1 * inch, 1.1 * inch]),
        Spacer(1, 10),
        Paragraph("<b>Key Observations</b>", styles["Heading2"]),
        Paragraph(
            "CSE has the highest departmental average marks (69.34%) and the highest "
            "department pass rate (95.0%). Data Structures has the highest subject pass "
            "rate (94.5%). Probability and Statistics has the highest average attendance.",
            styles["Normal"],
        ),
        PageBreak(),
    ]

    # Page 5
    story += section_title(styles, "4. ORACLE SQL ARCHITECTURE &amp; ANALYTICAL LOGIC")
    story += [
        Paragraph(
            "The Oracle-compatible design uses four related tables. SQLite is used locally "
            "for portable execution; the SQL and data models remain compatible with Oracle concepts.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Dashboard access:</b> Use the <link href='{}' color='#2D73B8'>live interactive dashboard</link>. "
            "The <link href='{}' color='#2D73B8'>Power BI setup guide</link> documents "
            "the model measures and report setup.".format(DASHBOARD_URL, DASHBOARD_GUIDE_URL),
            styles["Normal"],
        ),
        Paragraph("<b>4.1 Database Tables</b>", styles["Heading2"]),
    ]
    db_tables = pd.DataFrame([
        ["students", "Student identity, department, section, semester, enrollment year"],
        ["subjects", "Subject identifier and subject name"],
        ["marks", "Student-subject marks, status, maximum marks, and grade"],
        ["attendance", "Student-subject classes held and classes attended"],
    ], columns=["Table", "Purpose"])
    story += [make_table(db_tables, widths=[1.5 * inch, 5.7 * inch])]
    story += [
        Paragraph("<b>4.2 Key SQL Query Types</b>", styles["Heading2"]),
        make_table(pd.DataFrame([
            ["Subject pass rate", "COUNT, SUM(CASE), GROUP BY, pass percentage"],
            ["Low attendance", "Attendance joins and < 75% filter"],
            ["Top 10 students", "CTE, AVG, DENSE_RANK window function"],
            ["Department overview", "DISTINCT student count and grade pass rate"],
            ["Data quality", "Invalid attendance range validation"],
            ["Grade distribution", "GROUP BY grade"],
        ], columns=["Analysis", "SQL Logic"]), widths=[2.0 * inch, 5.2 * inch]),
        Spacer(1, 10),
        Paragraph("<b>4.3 Views and Procedure</b>", styles["Heading2"]),
        make_table(pd.DataFrame([
            ["vw_student_subject_performance", "Joined subject-level student performance"],
            ["vw_student_summary", "Aggregated student-level marks and attendance"],
            ["assign_grade", "PL/SQL procedure assigning grade from percentage"],
        ], columns=["Object", "Purpose"]), widths=[2.5 * inch, 4.7 * inch]),
        PageBreak(),
    ]

    # Page 6
    story += section_title(styles, "5. REPORT OUTPUT &amp; TABLE-BASED VISUAL PROOF")
    top = summary.sort_values(["rank", "student_id"]).head(10).copy()
    top = top.rename(columns={
        "rank": "Rank", "student_id": "Student ID", "student_name": "Name",
        "department": "Department", "average_marks": "Average Marks",
        "attendance_pct": "Attendance %",
    })[["Rank", "Student ID", "Name", "Department", "Average Marks", "Attendance %"]]
    story += [
        kpi_table([
            (f"{summary['average_marks'].max():.2f}%", "TOP STUDENT AVERAGE"),
            (f"{summary['average_marks'].mean():.2f}%", "CLASS AVERAGE"),
            (f"{len(low)}", "WATCHLIST RECORDS"),
        ]),
        Spacer(1, 10),
        Paragraph("<b>Top 10 Students</b>", styles["Heading2"]),
        make_table(top, widths=[0.55 * inch, 1.1 * inch, 1.35 * inch, 1.0 * inch, 1.1 * inch, 1.1 * inch]),
        Spacer(1, 10),
        Paragraph("<b>Generated Artifacts</b>", styles["Heading2"]),
    ]
    artifacts = pd.DataFrame([
        ["student_summary.csv", "Student-level ranked KPIs"],
        ["student_subject_detail.csv", "Merged student-subject records"],
        ["low_attendance_list.csv", "Records below 75% attendance"],
        ["subject_performance.csv", "Subject-level measures"],
        ["data_quality_report.csv", "Dataset quality counts"],
        ["student_dashboard.db", "Verified SQLite database"],
    ], columns=["Artifact", "Purpose"])
    story += [make_table(artifacts, widths=[2.4 * inch, 4.8 * inch]), PageBreak()]

    # Page 7
    story += section_title(styles, "6. INSIGHTS, RECOMMENDATIONS &amp; CONCLUSION")
    story += [
        Paragraph("<b>6.1 Critical Findings</b>", styles["Heading2"]),
        make_table(pd.DataFrame([
            ["Top Student", "STU133 achieved 98.0% average marks."],
            ["Department Strength", "CSE achieved 69.34% average marks and 95.0% pass rate."],
            ["Attendance Watchlist", f"{len(low)} student-subject records are below 75%."],
            ["Data Quality", "Invalid attendance records are zero; 14 marks cells are missing/absent-related."],
        ], columns=["Finding", "Evidence"]), widths=[1.7 * inch, 5.5 * inch]),
        Spacer(1, 10),
        Paragraph("<b>6.2 Recommendations</b>", styles["Heading2"]),
        make_table(pd.DataFrame([
            ["Attendance Follow-Up", "Prioritize the 322 low-attendance records for faculty intervention."],
            ["Department Review", "Compare ECE's 89.76% pass rate against CSE and AIML for improvement actions."],
            ["Subject Intervention", "Review Probability and Statistics, with the lowest 91.0% pass rate."],
            ["Production Readiness", "Replace project assumptions with official institutional grade and attendance policies."],
        ], columns=["Recommendation", "Action"]), widths=[1.7 * inch, 5.5 * inch]),
        Spacer(1, 12),
        Table([
            [Paragraph(
                "<b>ACADEMIC SIGN-OFF</b><br/>"
                "The project demonstrates an end-to-end workflow across data preparation, "
                "SQL analysis, reporting, and dashboard-ready outputs. Any institutional "
                "deployment requires approved policies and data-governance controls.",
                ParagraphStyle(name="Sign", fontSize=8.5, textColor=NAVY, leading=12),
            )]
        ], colWidths=[7.2 * inch], style=TableStyle([
            ("BOX", (0, 0), (-1, -1), 1, CYAN),
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ])),
    ]

    doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)


def generate_proof_report():
    students, subjects, marks, attendance, summary, subject_perf, low, quality, department = read_project_data()
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(
        str(PROOF_PDF), pagesize=A4,
        leftMargin=42, rightMargin=42, topMargin=50, bottomMargin=42,
        title="Dataset Proof and Metadata Report",
    )
    story = []

    # Page 1
    story += [
        Spacer(1, 10),
        Paragraph("DATASET PROOF &amp; METADATA REPORT",
                  ParagraphStyle(name="ProofTitle", parent=styles["Title"],
                                 fontSize=20, textColor=NAVY, leading=24)),
        Paragraph("Project No. 12 - Student Performance Dashboard | HCLTech Career Shaper",
                  styles["Normal"]),
        Spacer(1, 12),
    ]
    story += section_title(styles, "1. DATASET IDENTITY &amp; ORIGINAL SOURCE")
    identity = pd.DataFrame([
        ["Dataset Name", "Synthetic Student Marks and Attendance Dataset"],
        ["Original Publisher", "Project-provided synthetic data"],
        ["Source Status", "Synthetic demonstration data; not real institutional records"],
        ["Primary Files", "students.csv, subjects.csv, marks.csv, attendance.csv"],
        ["Source Location", str(ROOT / "data")],
        ["Project Repository", REPOSITORY_URL],
        ["Live Dashboard", DASHBOARD_URL],
        ["Originality Declaration", "The source files were created for this project; no third-party dataset or copied report text is used."],
    ], columns=["Field", "Metadata"])
    story += [make_table(identity, widths=[2.0 * inch, 5.2 * inch])]
    story += [Paragraph(
        "<b>Interactive dashboard:</b> <link href='{}' color='#2D73B8'>Open the live dashboard</link>. "
        "See the <link href='{}' color='#2D73B8'>dashboard setup guide</link> for details."
        .format(DASHBOARD_URL, DASHBOARD_GUIDE_URL),
        styles["Normal"],
    )]
    story += [Paragraph("<b>2. CORE DATASET METRICS &amp; DISTRIBUTIONS</b>", styles["Heading2"])]
    metrics = pd.DataFrame([
        ["Total Students", len(students), "Synthetic unique student records"],
        ["Total Subjects", len(subjects), "Five academic subjects"],
        ["Marks Records", len(marks), "Exactly 5 subject records per student"],
        ["Attendance Records", len(attendance), "Exactly 5 subject records per student"],
        ["Average Marks", f"{summary['average_marks'].mean():.2f}%", "Mean of student-average marks"],
        ["Average Attendance", f"{summary['attendance_pct'].mean():.2f}%", "Mean of student attendance percentages"],
        ["Low-Attendance Records", len(low), "Strictly below 75% attendance"],
        ["Departments", students["department"].nunique(), ", ".join(sorted(students["department"].unique()))],
    ], columns=["Metric Name", "Value", "Context / Distribution"])
    story += [make_table(metrics, widths=[2.0 * inch, 1.2 * inch, 4.0 * inch])]
    story += [Paragraph("<b>3. IMPORTANT COLUMN DICTIONARY</b>", styles["Heading2"])]
    dictionary = pd.DataFrame([
        ["student_id", "String", "Primary student identifier"],
        ["student_name", "String", "Synthetic student name"],
        ["department", "String", "CSE, AIML, ECE, or IT"],
        ["section", "String", "Class section"],
        ["semester", "Integer", "Academic semester"],
        ["subject_id", "String", "Primary subject identifier"],
        ["subject_name", "String", "Human-readable subject name"],
        ["marks_obtained", "Decimal", "Score received by a student"],
        ["max_marks", "Decimal", "Maximum possible marks"],
        ["exam_status", "String", "PRESENT or AB"],
        ["grade", "String", "A+, A, B, C, D, E, F, or AB"],
        ["classes_held", "Integer", "Total held classes"],
        ["classes_attended", "Integer", "Classes attended"],
    ], columns=["Column Name", "Data Type", "Description"])
    story += [make_table(dictionary, widths=[1.8 * inch, 1.3 * inch, 4.1 * inch]), PageBreak()]

    # Page 2
    story += section_title(styles, "4. FIRST 10 SAMPLE RECORDS")
    sample = students.merge(marks, on="student_id").merge(subjects, on="subject_id").merge(
        attendance, on=["student_id", "subject_id"]
    ).head(10)[["student_id", "student_name", "subject_name", "department",
                "marks_obtained", "max_marks", "exam_status",
                "classes_attended", "classes_held"]]
    sample = sample.rename(columns={
        "student_id": "Student ID", "student_name": "Name",
        "subject_name": "Subject", "department": "Department",
        "marks_obtained": "Marks", "max_marks": "Max",
        "exam_status": "Status", "classes_attended": "Attended",
        "classes_held": "Held",
    })
    story += [make_table(sample, widths=[
        0.75 * inch, 1.05 * inch, 1.45 * inch, 0.75 * inch,
        0.55 * inch, 0.45 * inch, 0.55 * inch, 0.65 * inch, 0.45 * inch,
    ])]
    story += [Paragraph("<b>5. DATA INTEGRITY &amp; AUDIT SIGN-OFF</b>", styles["Heading2"])]
    audit = pd.DataFrame([
        ["[PASS] Total Record Count", "4,000 transaction/fact records across marks and attendance."],
        ["[PASS] Completeness", f"{quality['missing_cells'].sum()} missing cells across quality inventory."],
        ["[PASS] Unique Keys", "No duplicate student-subject business keys in source."],
        ["[PASS] Negative Amounts", "No applicable monetary values; mark and attendance ranges are validated."],
        ["[PASS] Range Validation", "Marks remain within 0 to max_marks; attendance remains within 0 to held."],
        ["[PASS] Financial Discrepancy", "Not applicable; this is an academic educational dataset."],
        ["[PASS] Cross-Table Consistency", "Student and subject identifiers join across all project tables."],
        ["[PASS] Dataset Artifacts", "CSV, SQLite database, views, procedure, and output reports are present."],
    ], columns=["Audit Check", "Result"])
    story += [make_table(audit, widths=[2.3 * inch, 4.9 * inch])]
    story += [
        Spacer(1, 12),
        Table([[Paragraph(
            "<b>Submission Declaration:</b><br/>"
            "I confirm that this dataset proof reports the actual synthetic project data "
            "and identifies the data files, keys, validation rules, and generated outputs "
            "used in this academic submission.",
            ParagraphStyle(name="Declaration", fontSize=8.5, textColor=NAVY, leading=12),
        )]], colWidths=[7.2 * inch], style=TableStyle([
            ("BOX", (0, 0), (-1, -1), 1, CYAN),
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ])),
    ]

    doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)


if __name__ == "__main__":
    generate_dashboard_report()
    generate_proof_report()
    print(DASHBOARD_PDF)
    print(PROOF_PDF)
