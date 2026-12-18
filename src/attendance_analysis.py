import pandas as pd
from src.performance_analysis import safe_percentage


def attendance_kpis(df, column="attendance_percentage"):
    if column not in df.columns:
        return {"average_attendance": 0.0, "students_low_attendance": 0}
    values = pd.to_numeric(df[column], errors="coerce")
    return {
        "average_attendance": float(values.mean()) if values.notna().any() else 0.0,
        "students_low_attendance": int((values < 75).sum()),
    }


def attendance_categories(df, column="attendance_percentage"):
    values = pd.to_numeric(df[column], errors="coerce")
    bins = [-float("inf"), 75, 85, float("inf")]
    labels = ["At Risk (<75%)", "Watch (75-84.9%)", "Good (>=85%)"]
    return pd.cut(values, bins=bins, labels=labels, right=False).astype("object")


def attendance_performance_correlation(df, attendance_column="attendance_percentage", mark_column="g3"):
    if attendance_column not in df.columns or mark_column not in df.columns:
        return None
    result = df[[attendance_column, mark_column]].apply(pd.to_numeric, errors="coerce").dropna()
    return None if len(result) < 2 else float(result.corr().iloc[0, 1])
