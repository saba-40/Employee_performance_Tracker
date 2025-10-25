import csv
import os
from typing import List
from src.employee import Employee
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
DEFAULT_CSV = os.path.join(DATA_DIR, "employee.csv")

def ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)

def load_employees_from_csv(path: str = None) -> List[Employee]:
    if path is None:
        path = DEFAULT_CSV
    ensure_data_dir()
    if not os.path.exists(path):
        return []
    df = pd.read_csv(path)
    employees = []
    for _, row in df.iterrows():
        try:
            employees.append(Employee(
                name=row.get("employee_name"),
                department=row.get("department"),
                hours_worked=row.get("hours_worked"),
                tasks_completed=row.get("tasks_completed"),
                performance_rating=row.get("performance_rating")
            ))
        except Exception:
            continue
    return employees

def save_employees_to_csv(employees: List[Employee], path: str = None):
    if path is None:
        path = DEFAULT_CSV
    ensure_data_dir()
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["employee_name","department","hours_worked","tasks_completed","performance_rating"])
        for e in employees:
            writer.writerow([e.name, e.department, e.hours_worked, e.tasks_completed, e.get_rating()])
