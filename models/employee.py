class Employee:
    employee_count = 0

    def __init__(self, employee_id, name, email, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.department = department
        self.__salary = float(salary)
        Employee.employee_count += 1

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = value

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "salary": self.__salary
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["employee_id"], data["name"], data["email"],
                   data["department"], data["salary"])

    @staticmethod
    def valid_name(name):
        return bool(name.strip())

    def __str__(self):
        return (f"ID: {self.employee_id} | Name: {self.name} | "
                f"Email: {self.email} | Department: {self.department} | "
                f"Salary: {self.salary:.2f}")
