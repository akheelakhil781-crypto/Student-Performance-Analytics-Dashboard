import pandas as pd
from src.data_cleaning import standardize_columns, find_missing_values, find_duplicate_records, validate_marks, validate_attendance


def test_dataset_loading_and_missing_values(tmp_path):
    path = tmp_path / "data.csv"
    pd.DataFrame({"A": [1, None], "B": [2, 3]}).to_csv(path, index=False)
    loaded = pd.read_csv(path)
    assert find_missing_values(loaded)["A"] == 1


def test_standardize_and_duplicates():
    df = pd.DataFrame({" Student Name ": [1, 1], "G3 Score": [10, 10]})
    cleaned = standardize_columns(df)
    assert list(cleaned.columns) == ["student_name", "g3_score"]
    assert find_duplicate_records(cleaned) == 1


def test_mark_attendance_validation():
    marks = pd.DataFrame({"g1": [0, 21, 10], "g2": [-1, 20, 10]})
    assert validate_marks(marks, ["g1", "g2"], 0, 20) == {"g1": 1, "g2": 1}
    attendance = pd.DataFrame({"attendance_percentage": [-1, 101, 85, None]})
    assert validate_attendance(attendance) == {"below_zero": 1, "above_100": 1, "missing": 1}
