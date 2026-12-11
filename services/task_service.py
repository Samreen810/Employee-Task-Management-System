from datetime import date
from models.task import Task
from services.storage_service import StorageService
from config import PRIORITIES, STATUSES
from utils.helpers import prompt_nonempty, get_choice

class TaskService:
    def __init__(self, employee_service):
        self.storage = StorageService()
        self.employee_service = employee_service
        self.tasks = self.storage.load("tasks")
        self.update_history = []   # Stack: latest updates are at the end
        self.assignment_queue = [] # Queue: first task added is processed first

    def _save(self):
        self.storage.save("tasks", self.tasks)

    def _next_id(self):
        numbers = [int(k[1:]) for k in self.tasks if k.startswith("T") and k[1:].isdigit()]
        return f"T{max(numbers, default=100) + 1}"

    def create_task(self):
        try:
            title = prompt_nonempty("Task title: ")
            description = input("Description: ").strip()
            print("Priority: 1.Low  2.Medium  3.High")
            priority = PRIORITIES[get_choice("Choose priority: ", 1, 3) - 1]
            deadline = prompt_nonempty("Deadline (YYYY-MM-DD): ")
            date.fromisoformat(deadline)
            task = Task(self._next_id(), title, description, priority, deadline)
            self.tasks[task.task_id] = task.to_dict()
            self._save()
            print(f"Task created: {task.task_id}")
        except ValueError as error:
            print(f"Invalid input: {error}")

    def assign_task(self):
        task_id = prompt_nonempty("Task ID: ").upper()
        employee_id = prompt_nonempty("Employee ID: ").upper()
        if task_id not in self.tasks:
            print("Task not found.")
            return
        if not self.employee_service.get_employee(employee_id):
            print("Employee not found.")
            return
        self.assignment_queue.append((task_id, employee_id))
        queued_task, queued_employee = self.assignment_queue.pop(0)
        self.tasks[queued_task]["employee_id"] = queued_employee
        self._save()
        print(f"{queued_task} assigned to {queued_employee}.")

    def view_all_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        for data in self.tasks.values():
            task = Task.from_dict(data)
            overdue = " [OVERDUE]" if task.is_overdue() else ""
            print(str(task) + overdue)

    def view_employee_tasks(self, employee_id, completed_only=False):
        found = False
        for data in self.tasks.values():
            if data.get("employee_id") == employee_id:
                if completed_only and data["status"] != "Completed":
                    continue
                print(Task.from_dict(data))
                found = True
        if not found:
            print("No matching assigned tasks.")

    def update_task(self):
        task_id = prompt_nonempty("Task ID: ").upper()
        if task_id not in self.tasks:
            print("Task not found.")
            return
        print("1. Pending  2. In Progress  3. Completed")
        status = STATUSES[get_choice("New status: ", 1, 3) - 1]
        old = self.tasks[task_id]["status"]
        self.tasks[task_id]["status"] = status
        self.update_history.append((task_id, old, status))
        self._save()
        print("Task updated.")

    def update_employee_task_status(self, employee_id):
        task_id = prompt_nonempty("Task ID: ").upper()
        task = self.tasks.get(task_id)
        if not task or task.get("employee_id") != employee_id:
            print("You can update only your own assigned tasks.")
            return
        print("1. Pending  2. In Progress  3. Completed")
        status = STATUSES[get_choice("New status: ", 1, 3) - 1]
        old = task["status"]
        task["status"] = status
        self.update_history.append((task_id, old, status))
        self._save()
        print("Task status updated.")

    def get_task_iterator(self):
        return iter(self.tasks.values())

    def task_generator(self, employee_id=None):
        for data in self.tasks.values():
            if employee_id is None or data.get("employee_id") == employee_id:
                yield data
