"""Generate a PDF report for the Student Performance and Attendance Dashboard."""
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "Student_Performance_Attendance_Report.pdf"
REPOSITORY_URL = "https://github.com/krishnamaheshwaribdn-pixel/HCL_Project"
DASHBOARD_URL = "https://krishnamaheshwaribdn-pixel.github.io/HCL_Project/"
DASHBOARD_GUIDE_URL = (
    "https://github.com/krishnamaheshwaribdn-pixel/HCL_Project/blob/main/"
    "powerbi/DAX_MEASURES.md"
)


def moneyless(value):
    return str(value).strip()


def dataframe_table(dataframe, widths=None):
    data = [[moneyless(column) for column in dataframe.columns]]
    for row in dataframe.itertuples(index=False, name=None):
        data.append([moneyless(value) for value in row])

    table = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B7C9D6")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EAF2F8")]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return table


def build_report():
    summary = pd.read_csv(ROOT / "outputs" / "student_summary.csv")
    subject = pd.read_csv(ROOT / "outputs" / "subject_performance.csv")
    quality = pd.read_csv(ROOT / "outputs" / "data_quality_report.csv")

    department = pd.read_csv(
        ROOT / "outputs" / "sql_results" / "4_department_overview.csv"
    )

    average_attendance = summary["attendance_pct"].mean()
    pass_rate = (
        subject["pass_rate"].mean()
    )
    low_attendance_count = len(
        pd.read_csv(ROOT / "outputs" / "low_attendance_list.csv")
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=20,
        textColor=colors.HexColor("#1F4E78"),
        leading=24,
        spaceAfter=14,
    ))
    styles.add(ParagraphStyle(
        name="SectionHeading",
        parent=styles["Heading1"],
        fontSize=13,
        textColor=colors.HexColor("#1F4E78"),
        spaceBefore=12,
        spaceAfter=7,
    ))

    document = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=42,
        leftMargin=42,
        topMargin=42,
        bottomMargin=42,
        title="Student Performance and Attendance Dashboard Report",
    )

    story = [
        Paragraph("Student Performance and Attendance Dashboard", styles["ReportTitle"]),
        Paragraph("<b>Project Report</b>", styles["Heading2"]),
        Spacer(1, 10),
        Paragraph(
            "This report summarizes the synthetic student marks and attendance dataset "
            "using Python analysis and SQL-style reporting.",
            styles["Normal"],
        ),
        Paragraph(
            f"<b>Project repository:</b> {REPOSITORY_URL}",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Originality declaration:</b> This report and its synthetic dataset were "
            "created for this project. No real institutional records or third-party "
            "project report text have been copied.",
            styles["Normal"],
        ),
        Paragraph(
            "<b>Live dashboard:</b> <link href='{}' color='#2D73B8'>Open the interactive dashboard</link>. "
            "The <link href='{}' color='#2D73B8'>Power BI setup guide</link> includes "
            "the measures and report setup instructions.".format(DASHBOARD_URL, DASHBOARD_GUIDE_URL),
            styles["Normal"],
        ),
        Spacer(1, 10),
    ]

    kpi = pd.DataFrame([
        ["Students", 200],
        ["Subjects", 5],
        ["Marks records", 1_000],
        ["Attendance records", 1_000],
        ["Average student attendance", f"{average_attendance:.2f}%"],
        ["Low-attendance records", low_attendance_count],
        ["Average subject pass rate", f"{pass_rate:.2f}%"],
    ], columns=["KPI", "Result"])
    story.append(Paragraph("1. Executive Summary", styles["SectionHeading"]))
    story.append(dataframe_table(kpi, widths=[3.5 * inch, 2.3 * inch]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "The dataset contains 200 students and five subjects. The 75% attendance "
        "threshold is a project assumption; institutions should replace it with "
        "their approved policy.",
        styles["Normal"],
    ))

    story.append(Paragraph("2. Department Performance", styles["SectionHeading"]))
    department_display = department.rename(columns={
        "department": "Department",
        "students": "Students",
        "avg_marks_pct": "Average Marks %",
        "pass_rate_pct": "Pass Rate %",
    })
    story.append(dataframe_table(department_display, widths=[
        1.6 * inch, 1.2 * inch, 1.7 * inch, 1.4 * inch
    ]))

    story.append(Paragraph("3. Subject Performance", styles["SectionHeading"]))
    subject_display = subject.rename(columns={
        "subject_id": "Subject ID",
        "subject_name": "Subject",
        "average_marks": "Average Marks",
        "pass_rate": "Pass Rate %",
        "average_attendance": "Attendance %",
    })
    subject_display["Average Marks"] = subject_display["Average Marks"].round(2)
    subject_display["Pass Rate %"] = subject_display["Pass Rate %"].round(2)
    subject_display["Attendance %"] = subject_display["Attendance %"].round(2)
    story.append(dataframe_table(subject_display, widths=[
        0.8 * inch, 2.3 * inch, 1.2 * inch, 1.1 * inch, 1.1 * inch
    ]))

    story.append(PageBreak())
    story.append(Paragraph("4. Top 10 Students", styles["SectionHeading"]))
    top = summary.sort_values(["rank", "student_id"]).head(10).copy()
    top = top.rename(columns={
        "rank": "Rank",
        "student_id": "Student ID",
        "student_name": "Name",
        "department": "Department",
        "average_marks": "Average Marks %",
        "attendance_pct": "Attendance %",
        "attendance_status": "Attendance Status",
        "result_status": "Result",
    })
    top = top[
        ["Rank", "Student ID", "Name", "Department", "Average Marks %",
         "Attendance %", "Attendance Status", "Result"]
    ]
    top["Average Marks %"] = top["Average Marks %"].round(2)
    top["Attendance %"] = top["Attendance %"].round(2)
    story.append(dataframe_table(top, widths=[
        0.45 * inch, 0.75 * inch, 1.0 * inch, 0.75 * inch,
        0.85 * inch, 0.75 * inch, 1.0 * inch, 0.7 * inch
    ]))

    story.append(Paragraph("5. Data Quality", styles["SectionHeading"]))
    quality_display = quality.rename(columns={
        "table": "Table",
        "input_rows": "Input Rows",
        "unique_business_key_rows": "Unique Key Rows",
        "missing_cells": "Missing Cells",
    })
    story.append(dataframe_table(quality_display, widths=[
        1.4 * inch, 1.4 * inch, 1.8 * inch, 1.4 * inch
    ]))
    story.append(Paragraph(
        "Attendance validation returned no invalid records. The marks dataset contains "
        "14 missing values, all represented by absent records in the source data.",
        styles["Normal"],
    ))

    story.append(Paragraph("6. SQL Analysis", styles["SectionHeading"]))
    story.append(Paragraph(
        "<b>Grade distribution:</b> AB contributes zero for the overall student result "
        "and is not counted as a passed subject. <b>Low-attendance rule:</b> subject "
        "attendance below 75% is included in the watchlist.",
        styles["Normal"],
    ))

    story.append(Paragraph("7. Conclusion", styles["SectionHeading"]))
    story.append(Paragraph(
        "The project demonstrates a complete analytics workflow using Python for "
        "cleaning and KPI generation, Oracle SQL/PLSQL for storage and grade calculation, "
        "and table-based reports for academic review. The system identifies subject "
        "performance, department comparisons, low-attendance records, and top students.",
        styles["Normal"],
    ))

    document.build(story)
    return OUTPUT


if __name__ == "__main__":
    print(build_report())
