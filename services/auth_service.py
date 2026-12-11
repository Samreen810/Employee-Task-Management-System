from config import ADMIN_USERNAME, ADMIN_PASSWORD
from models.user import Admin, EmployeeUser

class AuthService:
    def admin_login(self):
        username = input("Admin username: ").strip()
        password = input("Admin password: ").strip()
        admin = Admin(ADMIN_USERNAME, ADMIN_PASSWORD, "admin")
        if username == admin.username and admin.verify_password(password):
            print(admin.dashboard_name())
            return True
        print("Invalid admin credentials.")
        return False

    def employee_login(self, employee_service):
        employee_id = input("Employee ID: ").strip().upper()
        employee = employee_service.get_employee(employee_id)
        if not employee:
            print("Employee not found.")
            return None
        # Demo login: employee ID is username and password is employee ID.
        username = input("Username (employee ID): ").strip().upper()
        password = input("Password (initially employee ID): ").strip()
        user = EmployeeUser(employee_id, employee_id, employee_id)
        if username == user.username and user.verify_password(password):
            print(user.dashboard_name())
            return employee
        print("Invalid employee credentials.")
        return None
