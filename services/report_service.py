from datetime import date
from collections import Counter

class ReportService:
    def __init__(self, employee_service, task_service):
        self.employee_service = employee_service
        self.task_service = task_service

    def generate_reports(self):
        employees = self.employee_service.employees
        tasks = self.task_service.tasks
        if not employees:
            print("No employees available for reports.")
            return
        for employee_id, employee in employees.items():
            assigned = [t for t in tasks.values() if t.get("employee_id") == employee_id]
            counts = Counter(t["status"] for t in assigned)
            total = len(assigned)
            completed = counts["Completed"]
            pending = counts["Pending"]
            progress = (completed / total * 100) if total else 0
            overdue = sum(
                1 for t in assigned
                if t["status"] != "Completed"
                and date.fromisoformat(t["deadline"]) < date.today()
            )
            print("\\n------------------------------")
            print(f"Employee: {employee['name']} ({employee_id})")
            print(f"Total: {total} | Completed: {completed} | "
                  f"Pending: {pending} | In Progress: {counts['In Progress']}")
            print(f"Overdue: {overdue} | Completion: {progress:.2f}%")
