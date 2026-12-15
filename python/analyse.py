"""Student Performance & Attendance Dashboard - reproducible analysis."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
ATTENDANCE_THRESHOLD = 75.0
PASS_MARK = 40.0


def load_data():
    students = pd.read_csv(DATA / "students.csv")
    subjects = pd.read_csv(DATA / "subjects.csv")
    marks = pd.read_csv(DATA / "marks.csv")
    attendance = pd.read_csv(DATA / "attendance.csv")
    return students, subjects, marks, attendance


def prepare_data(students, subjects, marks, attendance):
    for df in (students, subjects, marks, attendance):
        df.columns = df.columns.str.strip().str.lower()
    # Remove exact duplicates, preserve one record per business key.
    marks = marks.drop_duplicates(["student_id", "subject_id"], keep="last")
    attendance = attendance.drop_duplicates(["student_id", "subject_id"], keep="last")
    marks["marks_obtained"] = pd.to_numeric(marks["marks_obtained"], errors="coerce")
    marks["max_marks"] = pd.to_numeric(marks["max_marks"], errors="coerce")
    attendance["classes_held"] = pd.to_numeric(attendance["classes_held"], errors="coerce")
    attendance["classes_attended"] = pd.to_numeric(attendance["classes_attended"], errors="coerce")
    # Reject impossible attendance counts and invalid mark ranges into a quality report.
    attendance["attendance_valid"] = (attendance.classes_held > 0) & (attendance.classes_attended >= 0) & (attendance.classes_attended <= attendance.classes_held)
    marks["marks_valid"] = marks.exam_status.eq("AB") | ((marks.marks_obtained >= 0) & (marks.marks_obtained <= marks.max_marks))
    attendance = attendance[attendance.attendance_valid].copy()
    marks = marks[marks.marks_valid].copy()
    marks["percentage"] = (marks.marks_obtained / marks.max_marks * 100).round(2)
    marks["grade"] = marks.apply(lambda r: "AB" if r.exam_status == "AB" or pd.isna(r.marks_obtained) else
        "A+" if r.percentage >= 90 else "A" if r.percentage >= 80 else
        "B" if r.percentage >= 70 else "C" if r.percentage >= 60 else
        "D" if r.percentage >= 50 else "E" if r.percentage >= PASS_MARK else "F", axis=1)
    marks["pass_flag"] = marks.grade.isin(["A+", "A", "B", "C", "D", "E"])
    attendance["attendance_pct"] = (attendance.classes_attended / attendance.classes_held * 100).round(2)
    merged = (students.merge(marks, on="student_id", how="left")
              .merge(subjects, on="subject_id", how="left")
              .merge(attendance, on=["student_id", "subject_id"], how="left"))
    return merged, marks, attendance


def print_table(title, table, index=False):
    print(f"\n{title}")
    print(table.to_string(index=index))


def build_outputs():
    OUT.mkdir(exist_ok=True)
    students, subjects, marks, attendance = load_data()
    merged, marks_clean, attendance_clean = prepare_data(students, subjects, marks, attendance)
    # Student-level summary: average of subject percentages; absent is a zero for overall result.
    subject_result = merged.copy()
    subject_result["score_for_average"] = subject_result.percentage.fillna(0)
    summary = subject_result.groupby(["student_id", "student_name", "department", "section", "semester"], as_index=False).agg(
        average_marks=("score_for_average", "mean"),
        attendance_pct=("attendance_pct", "mean"),
        subjects_passed=("pass_flag", "sum"),
        subjects_registered=("subject_id", "nunique"))
    summary["average_marks"] = summary.average_marks.round(2)
    summary["attendance_status"] = summary.attendance_pct.ge(ATTENDANCE_THRESHOLD).map({True:"Eligible",False:"Low Attendance"})
    summary["result_status"] = ((summary.subjects_passed == summary.subjects_registered) & (summary.subjects_registered > 0)).map({True:"Pass",False:"Needs Review"})
    summary["rank"] = summary.average_marks.rank(method="min", ascending=False).astype(int)
    subject_result.to_csv(OUT/"student_subject_detail.csv", index=False)
    summary.sort_values(["rank","student_id"]).to_csv(OUT/"student_summary.csv", index=False)
    low = attendance_clean.merge(students, on="student_id").merge(subjects,on="subject_id")
    low = low[low.attendance_pct < ATTENDANCE_THRESHOLD].sort_values("attendance_pct")
    low.to_csv(OUT/"low_attendance_list.csv",index=False)
    by_subject = subject_result.groupby(["subject_id","subject_name"],as_index=False).agg(
        average_marks=("score_for_average","mean"), pass_rate=("pass_flag","mean"),
        average_attendance=("attendance_pct","mean"))
    by_subject["pass_rate"]=(by_subject.pass_rate*100).round(2)
    by_subject.to_csv(OUT/"subject_performance.csv",index=False)
    # Data quality report
    quality = pd.DataFrame([
        ["students",len(students),students.student_id.nunique(),students.isna().sum().sum()],
        ["marks",len(marks),marks.drop_duplicates(["student_id","subject_id"]).shape[0],marks.isna().sum().sum()],
        ["attendance",len(attendance),attendance.drop_duplicates(["student_id","subject_id"]).shape[0],attendance.isna().sum().sum()],
    ],columns=["table","input_rows","unique_business_key_rows","missing_cells"])
    quality.to_csv(OUT/"data_quality_report.csv",index=False)

    summary_table = pd.DataFrame([
        ["Students", len(students)],
        ["Subject records", len(subject_result)],
        ["Average class attendance", f"{attendance_clean.attendance_pct.mean():.2f}%"],
        ["Low-attendance records", len(low)],
        ["Class pass rate", f"{subject_result.pass_flag.mean()*100:.2f}%"],
    ], columns=["Metric", "Value"])
    print_table("Analysis Summary", summary_table)
    print_table(
        "Top 10 Students",
        summary.sort_values(["rank", "student_id"]).head(10)[
            ["rank", "student_id", "student_name", "department", "average_marks",
             "attendance_pct", "attendance_status", "result_status"]
        ].rename(columns={"rank": "Rank", "student_id": "Student ID",
                          "student_name": "Name", "department": "Department",
                          "average_marks": "Average Marks",
                          "attendance_pct": "Attendance %",
                          "attendance_status": "Attendance Status",
                          "result_status": "Result"}),
    )
    print_table("Subject Performance", by_subject)
    print_table("Data Quality", quality)
    print_table("Generated CSV Outputs", pd.DataFrame({
        "Output": [
            "student_subject_detail.csv",
            "student_summary.csv",
            "low_attendance_list.csv",
            "subject_performance.csv",
            "data_quality_report.csv",
        ],
        "Location": [str(OUT)] * 5,
    }))

if __name__ == "__main__":
    build_outputs()
