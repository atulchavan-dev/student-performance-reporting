-- ====================================================================
-- Analytical & Aggregation Queries: Academic Reporting
-- Author: Atul Chavan
-- Demonstrates: GROUP BY, Aggregations (AVG, COUNT, STDDEV),
--               CASE WHEN bracket bucketing, Subqueries, & Window Functions
-- ====================================================================

USE student_performance_db;

-- 1. Correlation Analysis: Attendance Brackets vs. Average Exam Score & Pass Rate
-- Links directly to the resume point: "study the link between attendance and semester exam scores"
SELECT 
    CASE 
        WHEN attendance_percentage >= 85 THEN '85% - 100% (High Attendance)'
        WHEN attendance_percentage >= 75 THEN '75% - 84.9% (Standard Attendance)'
        WHEN attendance_percentage >= 65 THEN '65% - 74.9% (Critical Attendance)'
        ELSE 'Below 65% (Severe Defaulters)'
    END AS attendance_tier,
    COUNT(*) AS total_students,
    ROUND(AVG(study_hours_per_week), 1) AS avg_study_hours,
    ROUND(AVG(assignment_score), 2) AS avg_assignment_score,
    ROUND(AVG(exam_score), 2) AS avg_exam_score,
    ROUND(SUM(CASE WHEN exam_score >= 40 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS pass_percentage,
    ROUND(SUM(CASE WHEN exam_score >= 75 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS distinction_rate
FROM academic_records
GROUP BY attendance_tier
ORDER BY avg_exam_score DESC;


-- 2. Department-Wise Academic Benchmarking
SELECT 
    department,
    COUNT(DISTINCT student_id) AS student_count,
    ROUND(AVG(attendance_percentage), 2) AS avg_attendance_pct,
    ROUND(AVG(study_hours_per_week), 1) AS avg_weekly_study_hours,
    ROUND(AVG(exam_score), 2) AS avg_score,
    MIN(exam_score) AS lowest_score,
    MAX(exam_score) AS highest_score,
    ROUND(SUM(CASE WHEN academic_status = 'Distinction' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS distinction_pct,
    ROUND(SUM(CASE WHEN academic_status = 'Fail' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS failure_rate
FROM academic_records
GROUP BY department
ORDER BY avg_score DESC;


-- 3. Subject Difficulty & Pass Rate Analysis
SELECT 
    subject,
    COUNT(*) AS total_assessments,
    ROUND(AVG(assignment_score), 2) AS avg_assignment,
    ROUND(AVG(exam_score), 2) AS avg_exam,
    ROUND(SUM(CASE WHEN exam_score < 40 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS fail_rate_pct,
    ROUND(SUM(CASE WHEN exam_score >= 85 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS top_performers_pct
FROM academic_records
GROUP BY subject
ORDER BY avg_exam ASC;


-- 4. High-Risk Student Identification (Students needing immediate intervention)
-- Attendance < 75% AND Exam Score < 45
SELECT 
    student_id,
    student_name,
    department,
    subject,
    attendance_percentage,
    study_hours_per_week,
    exam_score,
    grade,
    'Urgent Academic Mentoring Required' AS recommended_action
FROM academic_records
WHERE attendance_percentage < 75.0 AND exam_score < 45.0
ORDER BY exam_score ASC;


-- 5. Impact of Weekly Study Hours on Score Brackets
SELECT 
    CASE 
        WHEN study_hours_per_week >= 25 THEN '25+ hrs (Intensive Study)'
        WHEN study_hours_per_week >= 18 THEN '18 - 24 hrs (Consistent Study)'
        WHEN study_hours_per_week >= 10 THEN '10 - 17 hrs (Moderate Study)'
        ELSE '< 10 hrs (Low Effort)'
    END AS study_habit_category,
    COUNT(*) AS student_count,
    ROUND(AVG(attendance_percentage), 2) AS avg_attendance,
    ROUND(AVG(exam_score), 2) AS avg_final_score,
    ROUND(MIN(exam_score), 1) AS min_score,
    ROUND(MAX(exam_score), 1) AS max_score
FROM academic_records
GROUP BY study_habit_category
ORDER BY avg_final_score DESC;
