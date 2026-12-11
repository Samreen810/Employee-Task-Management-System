from services.auth_service import AuthService
from services.employee_service import EmployeeService
from services.task_service import TaskService
from services.report_service import ReportService
from utils.helpers import get_choice

def admin_menu(employee_service, task_service, report_service):
    while True:
        print("""
--- ADMIN MENU ---
1. Register Employee
2. View Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Create Task
7. Assign Task
8. View All Tasks
9. Update Task
10. Generate Reports
11. Logout
""")
        choice = get_choice("Choose: ", 1, 11)
        if choice == 1:
            employee_service.register_employee()
        elif choice == 2:
            employee_service.view_employees()
        elif choice == 3:
            employee_service.search_employee()
        elif choice == 4:
            employee_service.update_employee()
        elif choice == 5:
            employee_service.delete_employee()
        elif choice == 6:
            task_service.create_task()
        elif choice == 7:
            task_service.assign_task()
        elif choice == 8:
            task_service.view_all_tasks()
        elif choice == 9:
            task_service.update_task()
        elif choice == 10:
            report_service.generate_reports()
        else:
            break

def employee_menu(employee, task_service):
    while True:
        print("""
--- EMPLOYEE MENU ---
1. View My Profile
2. View Assigned Tasks
3. Update Task Status
4. View Completed Tasks
5. Logout
""")
        choice = get_choice("Choose: ", 1, 5)
        if choice == 1:
            print(employee)
        elif choice == 2:
            task_service.view_employee_tasks(employee.employee_id)
        elif choice == 3:
            task_service.update_employee_task_status(employee.employee_id)
        elif choice == 4:
            task_service.view_employee_tasks(employee.employee_id, completed_only=True)
        else:
            break

def main():
    auth = AuthService()
    employees = EmployeeService()
    tasks = TaskService(employees)
    reports = ReportService(employees, tasks)

    while True:
        print("""
=== EMPLOYEE TASK MANAGEMENT SYSTEM ===
1. Admin Login
2. Employee Login
3. Exit
""")
        choice = get_choice("Choose: ", 1, 3)
        if choice == 1:
            if auth.admin_login():
                admin_menu(employees, tasks, reports)
        elif choice == 2:
            employee = auth.employee_login(employees)
            if employee:
                employee_menu(employee, tasks)
        else:
            print("Thank you for using the application.")
            break

if __name__ == "__main__":
    main()
