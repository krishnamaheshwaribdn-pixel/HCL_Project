-- 1. Subject-wise pass rate (AB is treated as not passed).
SELECT s.subject_name,
       COUNT(*) AS registered_students,
       SUM(CASE WHEN m.grade IN ('A+','A','B','C','D','E') THEN 1 ELSE 0 END) AS passed,
       ROUND(100 * SUM(CASE WHEN m.grade IN ('A+','A','B','C','D','E') THEN 1 ELSE 0 END) / COUNT(*), 2) AS pass_rate_pct
FROM marks m JOIN subjects s ON s.subject_id=m.subject_id
GROUP BY s.subject_name ORDER BY pass_rate_pct DESC;

-- 2. Student-wise attendance and low-attendance list.
SELECT st.student_id, st.student_name, st.department, su.subject_name,
       a.classes_attended, a.classes_held,
       ROUND(100*a.classes_attended/a.classes_held,2) AS attendance_pct
FROM attendance a JOIN students st ON st.student_id=a.student_id
JOIN subjects su ON su.subject_id=a.subject_id
WHERE 100*a.classes_attended/a.classes_held < 75
ORDER BY attendance_pct, st.student_id;

-- 3. Top 10 students; DENSE_RANK preserves ties.
WITH student_avg AS (
  SELECT st.student_id, st.student_name, st.department,
         AVG(CASE WHEN m.exam_status='AB' THEN 0 ELSE m.marks_obtained/m.max_marks*100 END) AS avg_pct
  FROM students st JOIN marks m ON m.student_id=st.student_id
  GROUP BY st.student_id, st.student_name, st.department
), ranked AS (
  SELECT student_avg.*, DENSE_RANK() OVER (ORDER BY avg_pct DESC) AS performance_rank
  FROM student_avg
)
SELECT * FROM ranked WHERE performance_rank <= 10 ORDER BY performance_rank, student_id;

-- 4. Department-wise result overview.
SELECT st.department, COUNT(DISTINCT st.student_id) AS students,
       ROUND(AVG(CASE WHEN m.exam_status='AB' THEN 0 ELSE m.marks_obtained/m.max_marks*100 END),2) AS avg_marks_pct,
       ROUND(100*AVG(CASE WHEN m.grade IN ('A+','A','B','C','D','E') THEN 1 ELSE 0 END),2) AS pass_rate_pct
FROM students st JOIN marks m ON m.student_id=st.student_id
GROUP BY st.department ORDER BY st.department;

-- 5. Data quality: attendance records with invalid counts (should return no rows).
SELECT * FROM attendance WHERE classes_held <= 0 OR classes_attended < 0 OR classes_attended > classes_held;

-- 6. Grade distribution.
SELECT grade, COUNT(*) AS records FROM marks GROUP BY grade ORDER BY grade;
