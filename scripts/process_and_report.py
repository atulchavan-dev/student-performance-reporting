"""
Data Processing Pipeline & Excel Report Generator
Author: Atul Chavan
Tools: Python (Pandas, NumPy, OpenPyXL)

Features:
- Extracts CSV records
- Cleans and transforms fields (calculates metrics, correlation coefficients, tier classifications)
- Generates formatted Excel workbook with KPI summaries, department rankings,
  correlation analysis, and at-risk students for faculty review
- Exports JSON data payload for web-based interactive dashboard
"""

import json
import pandas as pd
import numpy as np

CSV_PATH = r"C:\Users\Dell\Desktop\student-performance-reporting\data\student_performance_data.csv"
EXCEL_REPORT_PATH = r"C:\Users\Dell\Desktop\student-performance-reporting\data\Faculty_Academic_Report.xlsx"
JSON_PAYLOAD_PATH = r"C:\Users\Dell\Desktop\student-performance-reporting\dashboard\data.json"

def process_pipeline():
    print("▶ Step 1: Loading raw academic dataset...")
    df = pd.read_csv(CSV_PATH)
    print(f"  Loaded {len(df)} rows across {df['department'].nunique()} departments.")

    # Data transformation
    # 1. Attendance Tier
    conditions_att = [
        df['attendance_percentage'] >= 85,
        (df['attendance_percentage'] >= 75) & (df['attendance_percentage'] < 85),
        (df['attendance_percentage'] >= 65) & (df['attendance_percentage'] < 75),
        df['attendance_percentage'] < 65
    ]
    tiers = ['Tier 1: 85%-100% (High)', 'Tier 2: 75%-84.9% (Standard)', 'Tier 3: 65%-74.9% (Critical)', 'Tier 4: <65% (Defaulter)']
    df['attendance_tier'] = np.select(conditions_att, tiers, default='Unknown')

    # 2. Study Habit Tier
    conditions_study = [
        df['study_hours_per_week'] >= 25,
        (df['study_hours_per_week'] >= 18) & (df['study_hours_per_week'] < 25),
        (df['study_hours_per_week'] >= 10) & (df['study_hours_per_week'] < 18),
        df['study_hours_per_week'] < 10
    ]
    study_tiers = ['25+ hrs (Intensive)', '18-24 hrs (Consistent)', '10-17 hrs (Moderate)', '<10 hrs (Low)']
    df['study_tier'] = np.select(conditions_study, study_tiers, default='Unknown')

    # 3. Overall performance category
    df['passed'] = df['exam_score'] >= 40

    # Key statistics & correlations
    corr_att_score = df['attendance_percentage'].corr(df['exam_score'])
    corr_study_score = df['study_hours_per_week'].corr(df['exam_score'])
    print(f"  Correlation (Attendance vs Exam Score): {corr_att_score:.3f}")
    print(f"  Correlation (Study Hours vs Exam Score): {corr_study_score:.3f}")

    # Summary tables
    # 1. Department Summary
    dept_summary = df.groupby('department').agg(
        total_students=('student_id', 'count'),
        avg_attendance=('attendance_percentage', lambda x: round(x.mean(), 2)),
        avg_study_hours=('study_hours_per_week', lambda x: round(x.mean(), 1)),
        avg_exam_score=('exam_score', lambda x: round(x.mean(), 2)),
        pass_rate_pct=('passed', lambda x: round(x.mean() * 100, 1)),
        distinction_count=('grade', lambda x: (x == 'A+').sum())
    ).reset_index().sort_values('avg_exam_score', ascending=False)

    # 2. Attendance vs Score breakdown
    att_summary = df.groupby('attendance_tier').agg(
        student_count=('student_id', 'count'),
        avg_attendance=('attendance_percentage', lambda x: round(x.mean(), 2)),
        avg_exam_score=('exam_score', lambda x: round(x.mean(), 2)),
        pass_rate_pct=('passed', lambda x: round(x.mean() * 100, 1))
    ).reset_index()

    # 3. Subject Summary
    subject_summary = df.groupby('subject').agg(
        total_assessments=('student_id', 'count'),
        avg_assignment=('assignment_score', lambda x: round(x.mean(), 2)),
        avg_exam_score=('exam_score', lambda x: round(x.mean(), 2)),
        fail_rate_pct=('passed', lambda x: round((1 - x.mean()) * 100, 1))
    ).reset_index().sort_values('avg_exam_score', ascending=False)

    # 4. At-risk students
    at_risk = df[(df['attendance_percentage'] < 75.0) & (df['exam_score'] < 45.0)][[
        'student_id', 'student_name', 'department', 'subject', 'attendance_percentage', 'study_hours_per_week', 'exam_score', 'grade'
    ]].sort_values('exam_score')

    # Step 2: Write multi-sheet formatted Excel report for faculty review
    print("▶ Step 2: Generating Excel Academic Report for Faculty Review...")
    with pd.ExcelWriter(EXCEL_REPORT_PATH, engine='openpyxl') as writer:
        dept_summary.to_excel(writer, sheet_name='Department Performance', index=False)
        att_summary.to_excel(writer, sheet_name='Attendance vs Score', index=False)
        subject_summary.to_excel(writer, sheet_name='Subject Breakdown', index=False)
        at_risk.to_excel(writer, sheet_name='At-Risk Interventions', index=False)
        df.to_excel(writer, sheet_name='Full Transformed Dataset', index=False)
    print(f"  ✓ Excel workbook created at {EXCEL_REPORT_PATH}")

    # Step 3: Write JSON payload for web dashboard
    print("▶ Step 3: Exporting JSON payload for dashboard...")
    payload = {
        "kpis": {
            "total_records": len(df),
            "overall_avg_score": round(float(df['exam_score'].mean()), 2),
            "overall_avg_attendance": round(float(df['attendance_percentage'].mean()), 2),
            "overall_pass_rate": round(float(df['passed'].mean() * 100), 1),
            "corr_attendance_score": round(float(corr_att_score), 2),
            "corr_study_score": round(float(corr_study_score), 2),
            "at_risk_count": len(at_risk)
        },
        "department_summary": dept_summary.to_dict(orient='records'),
        "attendance_summary": att_summary.to_dict(orient='records'),
        "subject_summary": subject_summary.to_dict(orient='records'),
        "at_risk_students": at_risk.to_dict(orient='records'),
        "grade_distribution": df['grade'].value_counts().to_dict(),
        "scatter_sample": df[['attendance_percentage', 'study_hours_per_week', 'exam_score', 'grade', 'department']].sample(200, random_state=42).to_dict(orient='records')
    }

    with open(JSON_PAYLOAD_PATH, 'w', encoding='utf-8') as f:
        json.dump(payload, f, indent=2)
    print(f"  ✓ JSON dashboard payload exported at {JSON_PAYLOAD_PATH}")
    print("✓ Data pipeline successfully executed!")

if __name__ == "__main__":
    process_pipeline()
