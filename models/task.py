from datetime import date

class Task:
    def __init__(self, task_id, title, description, priority,
                 deadline, status="Pending", employee_id=None):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.deadline = deadline
        self.status = status
        self.employee_id = employee_id

    def is_overdue(self):
        try:
            return self.status != "Completed" and date.fromisoformat(self.deadline) < date.today()
        except ValueError:
            return False

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

    def __str__(self):
        return (f"{self.task_id} | {self.title} | {self.priority} | "
                f"{self.deadline} | {self.status} | "
                f"Employee: {self.employee_id or 'Unassigned'}")
