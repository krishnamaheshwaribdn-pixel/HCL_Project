-- Oracle 19c+ compatible schema. Run as the project schema owner.
CREATE TABLE students (
  student_id VARCHAR2(10) PRIMARY KEY,
  student_name VARCHAR2(100) NOT NULL,
  department VARCHAR2(20) NOT NULL,
  section VARCHAR2(5) NOT NULL,
  semester NUMBER(2) NOT NULL,
  enrollment_year NUMBER(4) NOT NULL
);
CREATE TABLE subjects (
  subject_id VARCHAR2(10) PRIMARY KEY,
  subject_name VARCHAR2(100) NOT NULL
);
CREATE TABLE marks (
  student_id VARCHAR2(10) NOT NULL REFERENCES students(student_id),
  subject_id VARCHAR2(10) NOT NULL REFERENCES subjects(subject_id),
  marks_obtained NUMBER(5,2),
  max_marks NUMBER(5,2) DEFAULT 100 NOT NULL,
  exam_status VARCHAR2(10) DEFAULT 'PRESENT' NOT NULL,
  grade VARCHAR2(2),
  CONSTRAINT pk_marks PRIMARY KEY(student_id, subject_id),
  CONSTRAINT ck_marks_range CHECK (marks_obtained IS NULL OR (marks_obtained BETWEEN 0 AND max_marks)),
  CONSTRAINT ck_exam_status CHECK (exam_status IN ('PRESENT','AB'))
);
CREATE TABLE attendance (
  student_id VARCHAR2(10) NOT NULL REFERENCES students(student_id),
  subject_id VARCHAR2(10) NOT NULL REFERENCES subjects(subject_id),
  classes_held NUMBER(4) NOT NULL,
  classes_attended NUMBER(4) NOT NULL,
  CONSTRAINT pk_attendance PRIMARY KEY(student_id, subject_id),
  CONSTRAINT ck_attendance CHECK (classes_held > 0 AND classes_attended BETWEEN 0 AND classes_held)
);
CREATE INDEX ix_marks_subject ON marks(subject_id);
CREATE INDEX ix_attendance_subject ON attendance(subject_id);
