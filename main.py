from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, PieChart, LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from src.data_loader import load_uci_student_data
from src.data_cleaning import clean_uci_data, generate_synthetic_attendance, find_missing_values, find_duplicate_records
from src.performance_analysis import kpi_summary, subject_averages, assign_demo_grades
from src.attendance_analysis import attendance_kpis, attendance_categories, attendance_performance_correlation
from src.visualizations import create_public_charts, create_synthetic_attendance_charts


ROOT = Path(__file__).resolve().parent
PASS_MARK = 10


def export_dataframe(ws, df, table_title=None):
    if table_title:
        ws["A1"] = table_title
        ws["A1"].font = Font(bold=True, size=14)
        start_row = 3
    else:
        start_row = 1
    for column, name in enumerate(df.columns, 1):
        ws.cell(start_row, column, str(name))
        ws.cell(start_row, column).font = Font(bold=True, color="FFFFFF")
        ws.cell(start_row, column).fill = PatternFill("solid", fgColor="1F4E78")
    for row_index, row in enumerate(df.itertuples(index=False, name=None), start_row + 1):
        for column_index, value in enumerate(row, 1):
            if pd.isna(value):
                value = None
            ws.cell(row_index, column_index, value)


def create_excel(public_df, synthetic_df, output_path):
    wb = Workbook()
    wb.remove(wb.active)
    student_ws = wb.create_sheet("Student Data")
    performance_ws = wb.create_sheet("Performance Analysis")
    attendance_ws = wb.create_sheet("Attendance Analysis")
    dashboard_ws = wb.create_sheet("Dashboard")

    export_dataframe(student_ws, public_df)
    g1_letter = get_column_letter(public_df.columns.get_loc("g1") + 1)
    g2_letter = get_column_letter(public_df.columns.get_loc("g2") + 1)
    g3_letter = get_column_letter(public_df.columns.get_loc("g3") + 1)
    helper_overall_col = len(public_df.columns) + 1
    helper_status_col = len(public_df.columns) + 2
    helper_overall_letter = get_column_letter(helper_overall_col)
    helper_status_letter = get_column_letter(helper_status_col)
    student_ws.cell(1, helper_overall_col, "Overall Marks (Formula)")
    student_ws.cell(1, helper_status_col, "Pass Status (Formula)")
    for excel_row in range(2, len(public_df) + 2):
        student_ws.cell(excel_row, helper_overall_col, f"=AVERAGE({g1_letter}{excel_row}:{g3_letter}{excel_row})")
        student_ws.cell(excel_row, helper_status_col, f'=IF({helper_overall_letter}{excel_row}>={PASS_MARK},"Pass","Fail")')
    student_ws.freeze_panes = "A2"
    student_ws.auto_filter.ref = student_ws.dimensions
    for col in student_ws.columns:
        letter = get_column_letter(col[0].column)
        width = min(max(len(str(c.value or "")) for c in col) + 2, 28)
        student_ws.column_dimensions[letter].width = width

    subject_cols = [c for c in ("g1", "g2", "g3") if c in public_df]
    subject_summary = pd.DataFrame({
        "Period": [c.upper() for c in subject_cols],
        "Average Marks": [float(pd.to_numeric(public_df[c], errors="coerce").mean()) for c in subject_cols],
    })
    export_dataframe(performance_ws, subject_summary)
    performance_ws.freeze_panes = "A2"

    grades = assign_demo_grades(public_df["g3"])
    grade_counts = grades.value_counts().rename_axis("Demo Grade").reset_index(name="Students")
    performance_ws["D1"] = "Demo Grade"
    performance_ws["E1"] = "Students"
    performance_ws["D1"].font = Font(bold=True, color="FFFFFF")
    performance_ws["E1"].font = Font(bold=True, color="FFFFFF")
    performance_ws["D1"].fill = PatternFill("solid", fgColor="1F4E78")
    performance_ws["E1"].fill = PatternFill("solid", fgColor="1F4E78")
    for row_index, (grade, count) in enumerate(grade_counts.itertuples(index=False, name=None), 2):
        performance_ws.cell(row_index, 4, grade)
        performance_ws.cell(row_index, 5, count)
    performance_ws["G1"] = "Metric"
    performance_ws["H1"] = "Value"
    performance_ws["G1"].font = Font(bold=True, color="FFFFFF")
    performance_ws["H1"].font = Font(bold=True, color="FFFFFF")
    performance_ws["G1"].fill = PatternFill("solid", fgColor="1F4E78")
    performance_ws["H1"].fill = PatternFill("solid", fgColor="1F4E78")
    kpis = kpi_summary(public_df)
    for row, (name, value) in enumerate(kpis.items(), 2):
        performance_ws.cell(row, 7, name.replace("_", " ").title())
        performance_ws.cell(row, 8, value)

    export_dataframe(attendance_ws, synthetic_df)
    attendance_ws.freeze_panes = "A2"
    attendance_ws.auto_filter.ref = attendance_ws.dimensions
    for col in attendance_ws.columns:
        letter = get_column_letter(col[0].column)
        attendance_ws.column_dimensions[letter].width = min(max(len(str(c.value or "")) for c in col) + 2, 24)

    dashboard_ws["A1"] = "Student Performance Analytics Dashboard"
    dashboard_ws["A1"].font = Font(size=18, bold=True, color="FFFFFF")
    dashboard_ws["A1"].fill = PatternFill("solid", fgColor="1F4E78")
    dashboard_ws.merge_cells("A1:H1")
    dashboard_ws["A3"] = "Public UCI KPIs"
    dashboard_ws["A3"].font = Font(bold=True)
    dashboard_ws["A4"] = "Metric"
    dashboard_ws["B4"] = "Value"
    public_last_row = len(public_df) + 1
    public_formulas = {
        "total_students": f'=COUNTA(\'Student Data\'!A2:A{public_last_row})',
        "average_marks": f'=IFERROR(AVERAGE(\'Student Data\'!{helper_overall_letter}2:{helper_overall_letter}{public_last_row}),0)',
        "highest_marks": f'=IFERROR(MAX(\'Student Data\'!{helper_overall_letter}2:{helper_overall_letter}{public_last_row}),0)',
        "lowest_marks": f'=IFERROR(MIN(\'Student Data\'!{helper_overall_letter}2:{helper_overall_letter}{public_last_row}),0)',
        "pass_percentage": f'=IFERROR(COUNTIF(\'Student Data\'!{helper_status_letter}2:{helper_status_letter}{public_last_row},"Pass")/COUNTA(\'Student Data\'!A2:A{public_last_row})*100,0)',
        "fail_percentage": f'=IFERROR(COUNTIF(\'Student Data\'!{helper_status_letter}2:{helper_status_letter}{public_last_row},"Fail")/COUNTA(\'Student Data\'!A2:A{public_last_row})*100,0)',
    }
    for row, (name, value) in enumerate(kpis.items(), 5):
        dashboard_ws.cell(row, 1, name.replace("_", " ").title())
        dashboard_ws.cell(row, 2, public_formulas[name])

    dashboard_ws["D3"] = "Synthetic Attendance KPIs"
    dashboard_ws["D3"].font = Font(bold=True)
    dashboard_ws["D4"] = "Metric"
    dashboard_ws["E4"] = "Value"
    synthetic_kpis = attendance_kpis(synthetic_df)
    attendance_col = get_column_letter(synthetic_df.columns.get_loc("attendance_percentage") + 1)
    synthetic_last_row = len(synthetic_df) + 1
    synthetic_formulas = {
        "average_attendance": f'=IFERROR(AVERAGE(\'Attendance Analysis\'!{attendance_col}2:{attendance_col}{synthetic_last_row}),0)',
        "students_low_attendance": f'=COUNTIF(\'Attendance Analysis\'!{attendance_col}2:{attendance_col}{synthetic_last_row},"<75")',
    }
    for row, (name, value) in enumerate(synthetic_kpis.items(), 5):
        dashboard_ws.cell(row, 4, name.replace("_", " ").title())
        dashboard_ws.cell(row, 5, synthetic_formulas[name])

    chart = BarChart()
    chart.title = "Average Marks by Period"
    chart.y_axis.title = "Average Marks"
    chart_data = Reference(performance_ws, min_col=2, min_row=1, max_row=subject_summary.shape[0] + 1)
    chart_cats = Reference(performance_ws, min_col=1, min_row=2, max_row=subject_summary.shape[0] + 1)
    chart.add_data(chart_data, titles_from_data=True)
    chart.set_categories(chart_cats)
    dashboard_ws.add_chart(chart, "G3")

    dashboard_ws.column_dimensions["A"].width = 28
    dashboard_ws.column_dimensions["B"].width = 16
    dashboard_ws.column_dimensions["D"].width = 30
    dashboard_ws.column_dimensions["E"].width = 16
    dashboard_ws.freeze_panes = "A3"

    for ws in (performance_ws, attendance_ws, dashboard_ws):
        for row in ws.iter_rows():
            for cell in row:
                cell.alignment = Alignment(vertical="top")

    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)


def main():
    raw_public = ROOT / "data" / "raw" / "student-mat.csv"
    public_df = clean_uci_data(load_uci_student_data(raw_public))
    public_df.insert(0, "public_record_id", [f"UCI-MAT-{i:04d}" for i in range(1, len(public_df) + 1)])
    public_df["data_type"] = "Public"
    public_df["academic_period"] = "UCI Course Period"

    synthetic_df = generate_synthetic_attendance(size=len(public_df))

    processed = ROOT / "data" / "processed"
    processed.mkdir(parents=True, exist_ok=True)
    public_df.to_csv(processed / "student_public_clean.csv", index=False)
    synthetic_df.to_csv(processed / "attendance_synthetic.csv", index=False)

    public_df.to_csv(ROOT / "powerbi" / "public_student_data.csv", index=False)
    synthetic_df.to_csv(ROOT / "powerbi" / "synthetic_attendance_data.csv", index=False)

    kpis = kpi_summary(public_df)
    subjects = subject_averages(public_df, ("g1", "g2", "g3"))
    grades = assign_demo_grades(public_df["g3"])
    grade_distribution = grades.value_counts().rename_axis("demo_grade").reset_index(name="students")

    support = public_df.loc[pd.to_numeric(public_df["g3"], errors="coerce") < PASS_MARK].copy()
    support.to_csv(ROOT / "reports" / "students_requiring_support.csv", index=False)
    synthetic_support = synthetic_df.loc[
        (pd.to_numeric(synthetic_df["g3"], errors="coerce") < PASS_MARK) |
        (pd.to_numeric(synthetic_df["attendance_percentage"], errors="coerce") < 75)
    ].copy()
    synthetic_support.to_csv(ROOT / "reports" / "synthetic_students_requiring_support.csv", index=False)

    create_public_charts(public_df, ROOT / "reports")
    create_synthetic_attendance_charts(synthetic_df, ROOT / "reports")

    create_excel(public_df, synthetic_df, ROOT / "reports" / "student_performance_analysis.xlsx")

    pd.DataFrame([{"metric": k, "value": v} for k, v in kpis.items()]).to_csv(
        ROOT / "reports" / "student_performance_summary.csv", index=False)
    pd.DataFrame([{"subject": k, "average_marks": v} for k, v in subjects.items()]).to_csv(
        ROOT / "reports" / "subject_performance.csv", index=False)
    grade_distribution.to_csv(ROOT / "reports" / "grade_distribution.csv", index=False)
    synthetic_df.to_csv(ROOT / "reports" / "attendance_report.csv", index=False)

    correlation = attendance_performance_correlation(synthetic_df)
    report = [
        "# Student Performance Summary",
        "",
        "## Data provenance",
        "- Public academic records: UCI Student Performance dataset (Mathematics course).",
        "- Synthetic attendance: separately generated demonstration data; not real student records.",
        "- Synthetic records must not be presented as real students.",
        "",
        "## Demonstration rules",
        f"- Pass mark: final period mark G3 >= {PASS_MARK}/20.",
        "- Public support criterion: G3 < 10.",
        "- Synthetic support criterion: G3 < 10 or attendance < 75%.",
        "- Demonstration grades: Excellent >=16, Good >=14, Satisfactory >=12, Pass >=10, otherwise Needs Support.",
        "- The UCI dataset does not define these grades; they are project-configurable demonstration rules.",
        "",
        "## Actual public-data KPIs",
    ]
    for key, value in kpis.items():
        report.append(f"- {key.replace('_', ' ').title()}: {value:.2f}")
    report.extend([
        "",
        "## Subject/period averages",
    ])
    for key, value in subjects.items():
        report.append(f"- {key.upper()}: {value:.2f}")
    report.extend([
        "",
        "## Attendance",
        f"- Synthetic average attendance: {attendance_kpis(synthetic_df)['average_attendance']:.2f}%.",
        f"- Synthetic students below 75% attendance: {attendance_kpis(synthetic_df)['students_low_attendance']}.",
        f"- Synthetic attendance vs synthetic G3 correlation: {'N/A (<2 records)' if correlation is None else f'{correlation:.3f}'}.",
        "This correlation is demonstration-only and cannot be used to link public UCI records to real attendance.",
        "",
        "## Missing and duplicate checks",
        f"- Public missing values: {int(find_missing_values(public_df).sum())}.",
        f"- Public duplicate records: {find_duplicate_records(public_df)}.",
    ])
    (ROOT / "reports" / "student_performance_summary.md").write_text("\n".join(report), encoding="utf-8")


if __name__ == "__main__":
    main()
