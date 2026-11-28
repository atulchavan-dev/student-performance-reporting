-- ====================================================================
-- Student Performance and Academic Reporting Database Schema
-- Author: Atul Chavan
-- Engine: MySQL 8.x
-- ====================================================================

CREATE DATABASE IF NOT EXISTS student_performance_db;
USE student_performance_db;

-- ────────────────────────────────────────────────────────────────────
-- TABLE: academic_records
-- Raw transformed academic dataset for performance analysis
-- ────────────────────────────────────────────────────────────────────
DROP TABLE IF EXISTS academic_records;
CREATE TABLE academic_records (
    record_id              INT AUTO_INCREMENT PRIMARY KEY,
    student_id             INT NOT NULL,
    student_name           VARCHAR(120) NOT NULL,
    department             VARCHAR(80) NOT NULL,
    semester               INT NOT NULL,
    subject                VARCHAR(100) NOT NULL,
    attendance_percentage  DECIMAL(5,2) NOT NULL,
    study_hours_per_week   DECIMAL(4,1) NOT NULL,
    assignment_score       DECIMAL(4,1) NOT NULL,
    exam_score             DECIMAL(4,1) NOT NULL,
    grade                  VARCHAR(5) NOT NULL,
    academic_status        VARCHAR(30) NOT NULL,
    created_at             DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_student_id (student_id),
    INDEX idx_department (department),
    INDEX idx_subject (subject),
    INDEX idx_attendance (attendance_percentage),
    INDEX idx_exam_score (exam_score),
    INDEX idx_grade (grade)
) ENGINE=InnoDB;
