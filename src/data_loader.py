from pathlib import Path
import pandas as pd


def load_csv(path, separator=","):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path, sep=separator)


def load_uci_student_data(path):
    return load_csv(path, separator=";")


def validate_required_columns(df, required):
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return True
