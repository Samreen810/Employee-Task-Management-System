def prompt_nonempty(message, default=None):
    value = input(message).strip()
    if not value and default is not None:
        return default
    if not value:
        raise ValueError("This field cannot be empty.")
    return value

def get_choice(message, minimum, maximum):
    while True:
        try:
            value = int(input(message))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid number.")

def calculate_average(*values):
    return sum(values) / len(values) if values else 0

def update_record(record, **kwargs):
    record.update(kwargs)
    return record

def make_task_label(task):
    return lambda: f"{task.get('task_id')} - {task.get('title')}"

def recursive_count(items):
    if not items:
        return 0
    return 1 + recursive_count(items[1:])
