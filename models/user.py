from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, username, password):
        self.username = username
        self._password = password

    def verify_password(self, password):
        return self._password == password

    @abstractmethod
    def dashboard_name(self):
        pass

class Staff(User):
    def __init__(self, username, password, role):
        super().__init__(username, password)
        self.role = role

class Admin(Staff):
    def dashboard_name(self):
        return "Admin Dashboard"

class EmployeeUser(Staff):
    def __init__(self, username, password, employee_id):
        super().__init__(username, password, "employee")
        self.employee_id = employee_id

    def dashboard_name(self):
        return "Employee Dashboard"
