# Student Performance Analytics Dashboard

An end-to-end Python, Excel, and Power BI project for analyzing public UCI student performance records and a clearly labeled synthetic attendance demonstration dataset.

## 1. Project overview

The project loads and cleans public UCI Mathematics-course records, performs performance analysis, generates charts and reports, creates an Excel workbook, and prepares Power BI-ready CSV and documentation. It does not use private or personally identifiable student records.

## 2. Business problem

Educators and program leaders need reliable summaries of academic performance, pass/fail outcomes, and students who may require additional support. Attendance can be useful when valid matching records exist, but must not be inferred or fabricated for unrelated public records.

## 3. Objectives

- Standardize public student performance data.
- Calculate documented KPIs and support lists.
- Separate public and synthetic data.
- Produce Excel and Power BI deliverables.
- Add reproducible tests and documentation.

## 4. Technologies

Python 3.11+, Pandas, NumPy, Matplotlib, Seaborn, openpyxl, pytest, Microsoft Excel, Power BI Desktop, Git and GitHub.

## 5. Dataset sources

- **Public:** Cortez and Silva, “Student Performance,” UCI Machine Learning Repository, dataset 320, Mathematics course (`student-mat.csv`). Source: https://archive.ics.uci.edu/dataset/320/student+performance
- **Synthetic:** 395 demonstration attendance records generated locally by `generate_synthetic_attendance()`. They are not real students and are not linked to actual UCI students.

Dataset attribution and licensing: cite the UCI source and the dataset authors above. Review the UCI dataset page for current terms/license before redistribution or publication. The project stores the downloaded public source in `data/raw/` and preserves it without modification.

## 6. Public vs. synthetic data

The UCI records are public academic source data. The UCI source does not provide attendance in a form that can be safely matched to student records, and its `absences` field is not attendance percentage. Therefore attendance is not presented as public UCI attendance. `data/processed/attendance_synthetic.csv` is synthetic demonstration data. Synthetic attendance-versus-performance correlation must not be interpreted as evidence about UCI students or real students.

## 7. Project structure

```text
Student-Performance-Analytics-Dashboard/
├── data/raw/
├── data/processed/
├── notebooks/
├── src/
├── excel/
├── powerbi/
├── reports/
├── screenshots/
├── tests/
├── main.py
└── README.md
```

## 8. Installation

From the project directory:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` directly.

## 9. Python execution

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m pytest -v
```

The pipeline writes cleaned CSV files, Power BI CSV files, reports, charts, and `reports/student_performance_analysis.xlsx`.

## 10. Excel workbook

Open `reports/student_performance_analysis.xlsx` in Excel. It contains Student Data, Performance Analysis, Attendance Analysis and Dashboard sheets. openpyxl writes formulas, but formula cached results require recalculation in Excel/LibreOffice. Set Excel calculation to Automatic.

See [excel/README.md](excel/README.md) and [excel/excel_formulas.md](excel/excel_formulas.md).

## 11. Power BI

No `.pbix` is claimed. Follow [powerbi/README.md](powerbi/README.md) and [powerbi/dax_measures.md](powerbi/dax_measures.md) to create and save it manually in Power BI Desktop.

## 12. KPI formulas

- Average marks = mean of available G1, G2 and G3 marks for each student, then mean across students.
- Pass percentage = students with average G1-G3 >= pass mark / students with valid averages × 100.
- Fail percentage = 100 - pass percentage (or failed students / valid students × 100).
- Subject/period average = mean of that period’s available marks.
- Attendance percentage = available recorded attendance hours or sessions / scheduled attendance opportunities × 100. The synthetic generator produces percentages directly.
- Students requiring support = public G3 <10, or synthetic G3 <10 or synthetic attendance <75%.
- Missing/zero denominator handling: empty calculations return 0.0 where safe.

The UCI dataset's source/grading standard is not assumed. Pass mark 10/20 and grade bands are configurable demonstration rules, not UCI policy.

## 13. Actual findings

Using the included UCI Mathematics dataset:

- Total students: 395
- Average marks across G1-G3: 10.68/20
- Highest student average: 19.33/20
- Lowest student average: 1.33/20
- Pass percentage: 58.48%
- Fail percentage: 41.52%
- G1 average: 10.91
- G2 average: 10.71
- G3 average: 10.42
- Public missing values: 0
- Public duplicate records: 0

Synthetic attendance: average 82.07%, 114 students below 75%, and a 0.025 correlation with synthetic G3. This is demonstration-only.

## 14. Screenshots

Place verified dashboard screenshots in `screenshots/`. The README should be updated with relative links after screenshots are captured.

## 15. Limitations

- UCI records are course-period marks, not necessarily a subject-level school system.
- UCI does not provide matching real attendance percentages.
- Synthetic attendance cannot support real public-record findings.
- openpyxl formula cached values are not calculated.
- No `.pbix` is included or verified.
- The workbook's demonstration grade bands are not official.

## 16. Future improvements

- Add a genuinely public dataset containing matching attendance.
- Parameterize pass/grade rules in configuration.
- Add data-quality profiling and data dictionary.
- Build and verify `.pbix` in Power BI Desktop.
- Add screenshots and executive narrative.

## GitHub preparation

Do not push automatically. After reviewing for sensitive or unrelated files:

```powershell
git init
git add .
git commit -m "Create Student Performance Analytics Dashboard"
git branch -M main
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main
```

Create the GitHub repository first, replace placeholders, and ensure the `.gitignore` excludes `.venv/`, caches, and temporary Excel lock files.

## Completed vs. pending

Completed: project structure, public dataset acquisition, cleaning, analyses, charts, reports, Excel workbook generation, Power BI-ready CSV and guides, tests.

Pending/manual: verify formula cached values in Excel, create and save a genuine `.pbix`, and capture dashboard screenshots.
