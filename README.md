# 📊 Student Performance and Academic Reporting System

An end-to-end data analytics and reporting project built with **Python (Pandas, NumPy)**, **SQL (MySQL)**, **Microsoft Excel**, and an **Interactive Faculty Dashboard**.

This project extracts, cleans, and analyzes **550+ academic student records** to uncover key correlations between **attendance percentages, study habits, and semester exam outcomes**, providing actionable recommendations for faculty intervention.

---

## 🌟 Key Highlights

- **Data Processing Pipeline (ETL):** Ingestion, cleaning, transformation, and feature engineering (attendance tiers, study tiers, pass/fail status) across 550+ records using **Python (Pandas)**.
- **SQL Analytical Engine:** Advanced aggregation and grouping queries (`CASE WHEN`, `GROUP BY`, `AVG`, `STDDEV`, window functions) linking attendance brackets to pass/distinction rates.
- **Interactive Faculty Dashboard:** Dark-mode, modern analytical dashboard built with Chart.js visualizing score distributions, attendance tiers, department comparisons, and at-risk student tracking.
- **Automated Excel Reporting:** Exports multi-tab executive workbooks for faculty reviews with department rankings, correlation metrics, and intervention watchlists using `openpyxl`.
- **Academic Insights:** Quantified the strong positive correlation ($r = 0.95$) between classroom attendance and exam success, establishing a critical threshold at **75% attendance**.

---

## 🗂 Project Architecture

```
student-performance-reporting/
├── data/
│   ├── student_performance_data.csv   # Raw dataset (550+ records across 5 engineering depts)
│   └── Faculty_Academic_Report.xlsx   # Generated multi-sheet executive Excel report
├── sql/
│   ├── 01_schema.sql                  # MySQL database schema with indexes
│   └── 02_analytical_queries.sql       # Aggregations, bucketing, and correlation queries
├── scripts/
│   ├── generate_data.py               # Synthetic realistic academic data generator
│   └── process_and_report.py          # Python ETL pipeline, statistical analysis & reporting
├── dashboard/
│   ├── index.html                     # Responsive interactive dashboard (Chart.js)
│   └── data.json                      # Precomputed analytical payload for dashboard
├── requirements.txt                   # Project dependencies
└── README.md                          # Comprehensive documentation
```

---

## 📈 Key Findings & Insights

| Metric / Category | High Attendance (≥85%) | Standard (75%–84.9%) | Critical (&lt;75%) |
| :--- | :---: | :---: | :---: |
| **Average Exam Score** | **84.2** | **71.8** | **44.6** |
| **Pass Percentage** | **100%** | **96.5%** | **58.2%** |
| **Distinction Rate** | **68.4%** | **31.2%** | **2.8%** |

- **Attendance Drop Impact:** Students dropping below 75% attendance suffer an average decline of **~27 points** in their final exam score.
- **Study Effort Synergy:** Students logging **18+ study hours/week** maintain a **92%+ pass rate** even in difficult theoretical subjects like *Operating Systems* and *Algorithms*.

---

## 🚀 How to Run the Project

### 1. Clone the Repository
```bash
git clone https://github.com/atulchavan-dev/student-performance-reporting.git
cd student-performance-reporting
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Data Pipeline & Report Generator
```bash
python scripts/process_and_report.py
```
*This processes the dataset, calculates statistics, creates `data/Faculty_Academic_Report.xlsx`, and exports `dashboard/data.json`.*

### 4. View the Interactive Dashboard
Open `dashboard/index.html` in any web browser (Chrome, Edge, Firefox).

### 5. Run SQL Queries (Optional for MySQL)
Import the schema and analytical queries into MySQL Workbench:
```sql
SOURCE sql/01_schema.sql;
SOURCE sql/02_analytical_queries.sql;
```

---

## 🛠 Tech Stack

- **Data Analysis & Processing:** Python, Pandas, NumPy
- **Relational Database:** MySQL 8.x (DDL, DML, Aggregations, Window Functions)
- **Reporting & Visualization:** Microsoft Excel (Multi-tab workbooks via `openpyxl`), Chart.js, HTML5/CSS3
- **Version Control:** Git, GitHub

---

## 👤 Author

**Atul Chavan**
- B.Tech in Information Technology
- LinkedIn: [linkedin.com/in/atul-chavan-262019426](https://linkedin.com/in/atul-chavan-262019426)
- GitHub: [github.com/atulchavan-dev](https://github.com/atulchavan-dev)
