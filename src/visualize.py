import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd

sns.set_theme(style="whitegrid")

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def plot_performance_histogram(df: pd.DataFrame, save: bool = True):
    if df.empty:
        print("⚠️ DataFrame is empty. Cannot plot histogram.")
        return
    plt.figure(figsize=(8,5))
    sns.histplot(df["performance_rating"], bins=10, kde=True, color="teal")
    plt.title("Performance Rating Distribution")
    plt.xlabel("Performance Rating")
    plt.ylabel("Count")
    if save:
        plt.savefig(os.path.join(OUTPUT_DIR,"performance_distribution.png"), bbox_inches="tight")
        print("📊 Histogram saved")
    else:
        plt.show()
    plt.close()

def plot_bar_top_performers(df: pd.DataFrame, save: bool = True, top_n: int = 10):
    if df.empty:
        print("⚠️ DataFrame is empty. Cannot plot top performers.")
        return
    df = df.copy()
    df["performance_score"] = df["tasks_completed"] * df["performance_rating"]
    df_top = df.sort_values(by="performance_score", ascending=False).head(top_n)
    plt.figure(figsize=(8,5))
    sns.barplot(x="performance_score", y="employee_name", data=df_top, palette="viridis")
    plt.title("Top Employees by Performance Score")
    plt.xlabel("Performance Score")
    plt.ylabel("Employee Name")
    if save:
        plt.savefig(os.path.join(OUTPUT_DIR,"top_employees.png"), bbox_inches="tight")
        print("📊 Bar chart saved")
    else:
        plt.show()
    plt.close()
