CREATE OR REPLACE VIEW vw_student_subject_performance AS
SELECT st.student_id, st.student_name, st.department, st.section, st.semester,
       su.subject_id, su.subject_name, m.marks_obtained, m.max_marks, m.exam_status, m.grade,
       CASE WHEN m.exam_status='AB' OR m.marks_obtained IS NULL THEN 0
            ELSE ROUND(100*m.marks_obtained/m.max_marks,2) END AS marks_pct,
       a.classes_attended, a.classes_held,
       ROUND(100*a.classes_attended/a.classes_held,2) AS attendance_pct
FROM students st JOIN marks m ON m.student_id=st.student_id
JOIN subjects su ON su.subject_id=m.subject_id
JOIN attendance a ON a.student_id=st.student_id AND a.subject_id=m.subject_id;

CREATE OR REPLACE VIEW vw_student_summary AS
SELECT student_id, student_name, department, section, semester,
       ROUND(AVG(marks_pct),2) AS average_marks_pct,
       ROUND(AVG(attendance_pct),2) AS average_attendance_pct,
       SUM(CASE WHEN grade IN ('A+','A','B','C','D','E') THEN 1 ELSE 0 END) AS subjects_passed,
       COUNT(*) AS subjects_registered,
       CASE WHEN AVG(attendance_pct) >= 75 THEN 'Eligible' ELSE 'Low Attendance' END AS attendance_status
FROM vw_student_subject_performance
GROUP BY student_id, student_name, department, section, semester;
