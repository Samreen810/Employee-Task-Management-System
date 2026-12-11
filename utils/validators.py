import re

def valid_email(email):
    return bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email))

def valid_employee_id(employee_id):
    return bool(re.fullmatch(r"E\d+", employee_id))
