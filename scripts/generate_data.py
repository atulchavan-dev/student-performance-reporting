"""
Synthetic Academic Data Generator
Generates realistic 500+ student performance records
covering departments, attendance percentages, study hours, assignments,
and semester exam scores across subjects.
"""

import random
import csv
from datetime import datetime

random.seed(42)  # reproducible data

DEPARTMENTS = ["Information Technology", "Computer Science", "Electronics & Telecom", "Mechanical", "Civil"]
SUBJECTS = ["Data Structures & Algorithms", "Database Management Systems", "Operating Systems", "Computer Networks", "Software Engineering"]

def generate_records(num_records=550):
    first_names = [
        "Aarav", "Aditi", "Amit", "Ananya", "Atul", "Deepak", "Divya", "Gaurav", "Harsh", "Isha",
        "Karan", "Kavita", "Mayur", "Neha", "Nikhil", "Pooja", "Pranav", "Priya", "Rahul", "Rakesh",
        "Riya", "Rohan", "Rohit", "Sakshi", "Sameer", "Sanket", "Shreya", "Sneha", "Suresh", "Tanvi",
        "Varun", "Vikram", "Yash", "Zoya", "Manish", "Siddharth", "Pallavi", "Rupesh", "Kunal", "Meera"
    ]
    last_names = [
        "Chavan", "Patil", "Deshmukh", "Kulkarni", "Jadhav", "Gaikwad", "Sharma", "Verma", "Singh", "Pawar",
        "Shinde", "More", "Bhosale", "Wagh", "Kamble", "Sawant", "Mane", "Kadam", "Pandey", "Gupta"
    ]

    records = []
    student_id_base = 20240001

    for i in range(num_records):
        s_id = student_id_base + i
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        dept = random.choice(DEPARTMENTS)
        semester = random.choice([3, 4, 5, 6])
        subject = random.choice(SUBJECTS)
        
        # Study hours per week: 5 to 35
        study_hours_week = round(random.uniform(4.0, 32.0), 1)
        
        # Attendance: 50% to 100%
        # Stronger students tend to attend more
        base_factor = study_hours_week / 32.0
        attendance = min(100.0, max(52.0, round(50.0 + (base_factor * 45.0) + random.uniform(-8.0, 8.0), 1)))
        
        # Internal assignment score (out of 20)
        assignment_score = round(min(20.0, max(6.0, (attendance / 100.0) * 16.0 + (study_hours_week / 32.0) * 4.0 + random.uniform(-2.0, 2.0))), 1)
        
        # Exam score (out of 100) strongly correlated with attendance and study hours
        # Correlation logic:
        # Score = Attendance*0.45 + StudyHours*1.2 + Assignment*1.0 + Noise
        calc_score = (attendance * 0.45) + (study_hours_week * 1.25) + (assignment_score * 0.9) + random.uniform(-7.0, 7.0)
        exam_score = round(min(98.5, max(28.0, calc_score)), 1)
        
        # Grade classification
        if exam_score >= 85:
            grade = "A+"
            status = "Distinction"
        elif exam_score >= 75:
            grade = "A"
            status = "First Class"
        elif exam_score >= 60:
            grade = "B"
            status = "Second Class"
        elif exam_score >= 40:
            grade = "C"
            status = "Pass"
        else:
            grade = "F"
            status = "Fail"

        records.append({
            "student_id": s_id,
            "student_name": name,
            "department": dept,
            "semester": semester,
            "subject": subject,
            "attendance_percentage": attendance,
            "study_hours_per_week": study_hours_week,
            "assignment_score": assignment_score,
            "exam_score": exam_score,
            "grade": grade,
            "academic_status": status
        })

    return records

def save_csv(records, filepath):
    fieldnames = list(records[0].keys())
    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)
    print(f"✓ Generated {len(records)} records at {filepath}")

if __name__ == "__main__":
    data = generate_records(550)
    save_csv(data, r"C:\Users\Dell\Desktop\student-performance-reporting\data\student_performance_data.csv")
