import pandas as pd
import numpy as np


def standardize_columns(df):
    cleaned = df.copy()
    cleaned.columns = (
        cleaned.columns.str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )
    return cleaned


def find_missing_values(df):
    return df.isna().sum()


def find_duplicate_records(df):
    return int(df.duplicated().sum())


def validate_marks(df, mark_columns, minimum=0, maximum=20):
    invalid = {}
    for column in mark_columns:
        if column not in df.columns:
            continue
        values = pd.to_numeric(df[column], errors="coerce")
        invalid[column] = int(((values < minimum) | (values > maximum)).sum())
    return invalid


def validate_attendance(df, column="attendance_percentage"):
    if column not in df.columns:
        return {}
    values = pd.to_numeric(df[column], errors="coerce")
    return {
        "below_zero": int((values < 0).sum()),
        "above_100": int((values > 100).sum()),
        "missing": int(values.isna().sum()),
    }


def clean_uci_data(df):
    cleaned = standardize_columns(df)
    for column in ("g1", "g2", "g3"):
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
        cleaned[column] = cleaned[column].clip(lower=0, upper=20)
    cleaned = cleaned.drop_duplicates()
    return cleaned


def generate_synthetic_attendance(size=395, seed=2026):
    rng = np.random.default_rng(seed)
    attendance = rng.normal(82, 12, size).clip(35, 100).round(1)
    synthetic_marks = rng.normal(12.5, 3.2, size).clip(0, 20).round(1)
    return pd.DataFrame({
        "synthetic_student_id": [f"SYN-{i:04d}" for i in range(1, size + 1)],
        "attendance_percentage": attendance,
        "g3": synthetic_marks,
        "academic_period": ["Demonstration Period"] * size,
        "data_type": ["Synthetic"] * size,
    })
