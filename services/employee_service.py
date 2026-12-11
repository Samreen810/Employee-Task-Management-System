import re
from models.employee import Employee
from services.storage_service import StorageService
from utils.validators import valid_email
from utils.helpers import prompt_nonempty

class EmployeeService:
    def __init__(self):
        self.storage = StorageService()
        self.employees = self.storage.load("employees")

    def _save(self):
        self.storage.save("employees", self.employees)

    def _next_id(self):
        numbers = [int(k[1:]) for k in self.employees if re.fullmatch(r"E\d+", k)]
        return f"E{max(numbers, default=100) + 1}"

    def register_employee(self):
        try:
            name = prompt_nonempty("Employee name: ")
            email = prompt_nonempty("Email: ")
            if not valid_email(email):
                raise ValueError("Invalid email address.")
            department = prompt_nonempty("Department: ")
            salary = float(input("Salary: "))
            if salary < 0:
                raise ValueError("Salary cannot be negative.")
            employee_id = self._next_id()
            employee = Employee(employee_id, name, email, department, salary)
            self.employees[employee_id] = employee.to_dict()
            self._save()
            print(f"Employee registered successfully. ID: {employee_id}")
        except ValueError as error:
            print(f"Input error: {error}")

    def get_employee(self, employee_id):
        data = self.employees.get(employee_id.upper())
        return Employee.from_dict(data) if data else None

    def view_employees(self):
        if not self.employees:
            print("No employees registered.")
            return
        for data in self.employees.values():
            print(Employee.from_dict(data))

    def search_employee(self):
        query = prompt_nonempty("Enter employee ID or name: ").strip()
        matches = [d for d in self.employees.values()
                   if d["employee_id"].lower() == query.lower()
                   or query.lower() in d["name"].lower()]
        if not matches:
            print("Employee not found.")
        for data in matches:
            print(Employee.from_dict(data))

    def update_employee(self):
        employee_id = prompt_nonempty("Employee ID: ").upper()
        data = self.employees.get(employee_id)
        if not data:
            print("Invalid employee ID.")
            return
        print("Press Enter to keep the existing value.")
        for field in ("name", "email", "department", "salary"):
            value = input(f"{field.title()} [{data[field]}]: ").strip()
            if not value:
                continue
            if field == "email" and not valid_email(value):
                print("Invalid email. Keeping old value.")
            elif field == "salary":
                try:
                    number = float(value)
                    if number < 0:
                        raise ValueError
                    data[field] = number
                except ValueError:
                    print("Invalid salary. Keeping old value.")
            else:
                data[field] = value
        self.employees[employee_id] = data
        self._save()
        print("Employee details updated.")

    def delete_employee(self):
        employee_id = prompt_nonempty("Employee ID to delete: ").upper()
        if employee_id not in self.employees:
            print("Invalid employee ID.")
            return
        del self.employees[employee_id]
        self._save()
        print("Employee deleted. Any tasks assigned to this ID remain unassigned only if manually reassigned.")
