import pandas as pd
from typing import List
from src.employee import Employee

def employees_to_dataframe(employees: List[Employee]) -> pd.DataFrame:
    return pd.DataFrame([e.to_dict() for e in employees])

def performance_stats(df: pd.DataFrame) -> dict:
    """Return basic performance stats from DataFrame with native Python types."""
    if df.empty:
        return {}
    df = df.copy()
    df["performance_score"] = df["tasks_completed"] * df["performance_rating"]

    stats = {
        "Total Employees": int(len(df)),
        "Average Hours Worked": float(df["hours_worked"].mean()),
        "Average Tasks Completed": float(df["tasks_completed"].mean()),
        "Average Rating": float(df["performance_rating"].mean()),
        "Highest Performance Score": float(df["performance_score"].max()),
    }
    return stats


def top_performers(df: pd.DataFrame, top_n: int = 3):
    df = df.copy()
    df["performance_score"] = df["tasks_completed"] * df["performance_rating"]
    return df.sort_values(by="performance_score", ascending=False).head(top_n)

def department_performance(df: pd.DataFrame):
    df = df.copy()
    df["performance_score"] = df["tasks_completed"] * df["performance_rating"]
    return df.groupby("department")["performance_score"].mean().sort_values(ascending=False)
