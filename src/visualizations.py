from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")


def save_figure(fig, output_dir, filename):
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(Path(output_dir) / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def create_public_charts(df, output_dir):
    df = df.copy()
    df["overall_marks"] = df[[c for c in ("g1", "g2", "g3") if c in df]].mean(axis=1)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["overall_marks"].dropna(), bins=20, kde=True, ax=ax)
    ax.set(title="Distribution of Overall Marks (UCI Public Data)", xlabel="Overall Marks (0-20)", ylabel="Students")
    save_figure(fig, output_dir, "performance_distribution.png")

    subject_cols = [c for c in ("g1", "g2", "g3") if c in df]
    fig, ax = plt.subplots(figsize=(8, 5))
    pd.Series({c.upper(): df[c].mean() for c in subject_cols}).sort_values().plot(kind="barh", ax=ax)
    ax.set(title="Average Marks by Period", xlabel="Average Marks")
    save_figure(fig, output_dir, "period_averages.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    if "g3" in df:
        sns.scatterplot(data=df, x="absences", y="g3", ax=ax)
        ax.set(title="Absences vs Final Grade (Public UCI Data)", xlabel="Absences", ylabel="G3 Final Grade")
    save_figure(fig, output_dir, "absences_vs_final_grade.png")


def create_synthetic_attendance_charts(df, output_dir):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["attendance_percentage"].dropna(), bins=20, ax=ax)
    ax.set(title="Synthetic Attendance Distribution", xlabel="Attendance Percentage", ylabel="Synthetic Students")
    save_figure(fig, output_dir, "synthetic_attendance_distribution.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x="attendance_percentage", y="g3", ax=ax)
    ax.set(title="Synthetic Attendance vs Synthetic Marks", xlabel="Attendance Percentage", ylabel="Synthetic G3")
    save_figure(fig, output_dir, "synthetic_attendance_vs_marks.png")
