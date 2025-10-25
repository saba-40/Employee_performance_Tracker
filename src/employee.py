class Employee:
    def __init__(self, name: str, department: str, hours_worked: int, tasks_completed: int, performance_rating: float):
        self.name = str(name)
        self.department = str(department)

        try:
            self.hours_worked = int(hours_worked)
        except (ValueError, TypeError):
            raise ValueError("Hours worked must be an integer")

        try:
            self.tasks_completed = int(tasks_completed)
        except (ValueError, TypeError):
            raise ValueError("Tasks completed must be an integer")

        try:
            self._performance_rating = float(performance_rating)
        except (ValueError, TypeError):
            raise ValueError("Performance rating must be a number")

    def get_rating(self) -> float:
        return self._performance_rating

    def set_rating(self, new_rating: float):
        try:
            self._performance_rating = float(new_rating)
        except (ValueError, TypeError):
            print("⚠️ Invalid rating. Please enter a numeric value.")

    def performance_score(self):
        return self.tasks_completed * self._performance_rating

    def to_dict(self) -> dict:
        return {
            "employee_name": self.name,
            "department": self.department,
            "hours_worked": self.hours_worked,
            "tasks_completed": self.tasks_completed,
            "performance_rating": self._performance_rating
        }

    def __repr__(self):
        return (f"Name:{self.name}, Department:{self.department}, "
                f"Hours_Worked:{self.hours_worked}, Tasks_Completed:{self.tasks_completed}, "
                f"Performance_Rating:{self._performance_rating})")
