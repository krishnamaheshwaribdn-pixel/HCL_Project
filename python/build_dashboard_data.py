"""Build the static dashboard data file from the project's analysis outputs."""
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dashboard" / "data.json"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def number(value):
    if value == "":
        return None
    return float(value)


def build_dashboard_data():
    summary = read_csv(ROOT / "outputs" / "student_summary.csv")
    details = read_csv(ROOT / "outputs" / "student_subject_detail.csv")
    subjects = read_csv(ROOT / "outputs" / "subject_performance.csv")

    data = {
        "students": [
            {
                "student_id": row["student_id"],
                "student_name": row["student_name"],
                "department": row["department"],
                "section": row["section"],
                "average_marks": number(row["average_marks"]),
                "attendance_pct": number(row["attendance_pct"]),
                "rank": int(row["rank"]),
            }
            for row in summary
        ],
        "details": [
            {
                "student_id": row["student_id"],
                "student_name": row["student_name"],
                "department": row["department"],
                "subject_id": row["subject_id"],
                "subject_name": row["subject_name"],
                "score_for_average": number(row["score_for_average"]),
                "pass_flag": row["pass_flag"].lower() == "true",
                "attendance_pct": number(row["attendance_pct"]),
            }
            for row in details
        ],
        "subjects": [
            {
                "subject_id": row["subject_id"],
                "subject_name": row["subject_name"],
            }
            for row in subjects
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return OUTPUT


if __name__ == "__main__":
    print(build_dashboard_data())
