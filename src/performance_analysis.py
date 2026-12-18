import pandas as pd


def safe_percentage(numerator, denominator):
    if denominator in (0, None) or pd.isna(denominator):
        return 0.0
    return float(numerator / denominator * 100)


def average_marks(df, mark_columns):
    existing = [column for column in mark_columns if column in df.columns]
    if not existing:
        return 0.0
    values = df[existing].apply(pd.to_numeric, errors="coerce")
    return float(values.stack().mean()) if not values.stack().empty else 0.0


def kpi_summary(df, mark_columns=("g1", "g2", "g3"), pass_mark=10):
    existing = [column for column in mark_columns if column in df.columns]
    numeric = df[existing].apply(pd.to_numeric, errors="coerce") if existing else pd.DataFrame()
    if numeric.empty:
        overall = pd.Series(dtype="float64")
    else:
        overall = numeric.mean(axis=1)
    passing = int((overall >= pass_mark).sum()) if not overall.empty else 0
    total = int(overall.notna().sum())
    return {
        "total_students": total,
        "average_marks": float(overall.mean()) if total else 0.0,
        "highest_marks": float(overall.max()) if total else 0.0,
        "lowest_marks": float(overall.min()) if total else 0.0,
        "pass_percentage": safe_percentage(passing, total),
        "fail_percentage": safe_percentage(total - passing, total),
    }


def subject_averages(df, mark_columns):
    return {column: float(pd.to_numeric(df[column], errors="coerce").mean())
            for column in mark_columns if column in df.columns}


def assign_demo_grades(series, excellent=16, good=14, satisfactory=12, pass_mark=10):
    def grade(value):
        if pd.isna(value):
            return "Missing"
        if value >= excellent:
            return "Excellent"
        if value >= good:
            return "Good"
        if value >= satisfactory:
            return "Satisfactory"
        if value >= pass_mark:
            return "Pass"
        return "Needs Support"
    return series.apply(grade)
