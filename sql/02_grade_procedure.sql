-- Grade policy used in this academic demonstration project.
CREATE OR REPLACE PROCEDURE assign_grade (
  p_student_id IN marks.student_id%TYPE,
  p_subject_id IN marks.subject_id%TYPE
) AS
  v_marks marks.marks_obtained%TYPE;
  v_max marks.max_marks%TYPE;
  v_status marks.exam_status%TYPE;
  v_pct NUMBER;
  v_grade marks.grade%TYPE;
BEGIN
  SELECT marks_obtained, max_marks, exam_status
    INTO v_marks, v_max, v_status
    FROM marks
   WHERE student_id = p_student_id AND subject_id = p_subject_id
   FOR UPDATE;
  IF v_status = 'AB' OR v_marks IS NULL THEN
    v_grade := 'AB';
  ELSE
    v_pct := (v_marks / v_max) * 100;
    v_grade := CASE
      WHEN v_pct >= 90 THEN 'A+'
      WHEN v_pct >= 80 THEN 'A'
      WHEN v_pct >= 70 THEN 'B'
      WHEN v_pct >= 60 THEN 'C'
      WHEN v_pct >= 50 THEN 'D'
      WHEN v_pct >= 40 THEN 'E'
      ELSE 'F'
    END;
  END IF;
  UPDATE marks SET grade = v_grade
   WHERE student_id = p_student_id AND subject_id = p_subject_id;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20001, 'Student/subject mark record was not found.');
END;
/

BEGIN
  FOR r IN (SELECT student_id, subject_id FROM marks) LOOP
    assign_grade(r.student_id, r.subject_id);
  END LOOP;
  COMMIT;
END;
/
