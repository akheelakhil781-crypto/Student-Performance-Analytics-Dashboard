import pandas as pd
from src.performance_analysis import kpi_summary, average_marks, safe_percentage
from src.attendance_analysis import attendance_kpis


def test_kpis_and_pass_fail():
    df = pd.DataFrame({"g1": [10, 5], "g2": [12, 5], "g3": [12, 8]})
    kpis = kpi_summary(df)
    assert kpis["total_students"] == 2
    assert kpis["pass_percentage"] == 50.0
    assert kpis["fail_percentage"] == 50.0
    assert round(kpis["average_marks"], 6) == 8.666667


def test_average_marks_empty_and_zero_denominator():
    assert average_marks(pd.DataFrame(), ["g1"]) == 0.0
    assert safe_percentage(10, 0) == 0.0
    assert kpi_summary(pd.DataFrame())["total_students"] == 0


def test_attendance_empty():
    assert attendance_kpis(pd.DataFrame())["average_attendance"] == 0.0
