from src.storage import load_employees_from_csv, save_employees_to_csv
from src.analysis import employees_to_dataframe, performance_stats, top_performers
from src.visualize import plot_performance_histogram, plot_bar_top_performers
from src.employee import Employee
import os
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)
def show_employees(employees):
    for e in employees:
        print(e)
def add_employee_object(employees, name, department, hours, tasks, rating):
    employees.append(Employee(name, department, hours, tasks, rating))

def interactive_menu():
    employees = load_employees_from_csv()
    print(f"✅ Loaded {len(employees)} employees.\n")
    while True:
        print("\n📊 EMPLOYEE PERFORMANCE TRACKER")
        print("1. Show all employees")
        print("2. Add new employee")
        print("3. Basic performance stats")
        print("4. Show top performers")
        print("5. Generate visual reports")
        print("6. Save & Exit")
        print("0. Exit without saving")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            show_employees(employees)
        elif choice == "2":
            name = input("Name: ").strip()
            dept = input("Department: ").strip()
            hours = int(input("Hours Worked: "))
            tasks = int(input("Tasks Completed: "))
            rating = float(input("Performance Rating: "))
            add_employee_object(employees, name, dept, hours, tasks, rating)
            print("✅ Employee added.")
        elif choice == "3":
            df = employees_to_dataframe(employees)
            stats = performance_stats(df)
            if stats:
                print("\n📈 Basic Performance Stats:\n")
                print(f"{'Metric':<25} | {'Value'}")
                print("-" * 40)
                for key, value in stats.items():
                    print(f"{key:<25} | {value}")
            else:
                print("⚠️ No employee data available to show stats.")
        elif choice == "4":
            df = employees_to_dataframe(employees)
            top_df = top_performers(df)
            if not top_df.empty:
                print("\n🏆 Top Performers:\n")
                print(top_df.to_string(index=False))
            else:
                print("⚠️ No employee data available to show top performers.")
        elif choice == "5":
            df = employees_to_dataframe(employees)
            plot_performance_histogram(df)
            plot_bar_top_performers(df)
        elif choice == "6":
            save_employees_to_csv(employees)
            print("Data saved. Exiting.")
            break
        elif choice == "0":
            print("Exiting without saving.")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")
if __name__ == "__main__":
    interactive_menu()
