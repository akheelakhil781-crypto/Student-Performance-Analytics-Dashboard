from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from main import create_excel


def test_excel_output_generation(tmp_path):
    public_df = pd.DataFrame({
        "public_record_id": ["UCI-1", "UCI-2"],
        "g1": [10, 12],
        "g2": [11, 13],
        "g3": [10, 14],
        "data_type": ["Public", "Public"],
        "academic_period": ["UCI Course Period", "UCI Course Period"],
    })
    synthetic_df = pd.DataFrame({
        "synthetic_student_id": ["SYN-1", "SYN-2"],
        "attendance_percentage": [80.0, 70.0],
        "g3": [12.0, 8.0],
        "academic_period": ["Demonstration Period", "Demonstration Period"],
        "data_type": ["Synthetic", "Synthetic"],
    })
    output = tmp_path / "dashboard.xlsx"
    create_excel(public_df, synthetic_df, output)
    assert output.exists()
    wb = load_workbook(output, data_only=False)
    assert wb.sheetnames == ["Student Data", "Performance Analysis", "Attendance Analysis", "Dashboard"]
