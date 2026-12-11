import json
from pathlib import Path
from config import EMPLOYEES_FILE, TASKS_FILE, USERS_FILE

class StorageService:
    FILES = {
        "employees": EMPLOYEES_FILE,
        "tasks": TASKS_FILE,
        "users": USERS_FILE
    }

    def __init__(self):
        for filename in self.FILES.values():
            Path(filename).parent.mkdir(parents=True, exist_ok=True)
            path = Path(filename)
            if not path.exists():
                path.write_text("{}", encoding="utf-8")

    def load(self, key):
        path = Path(self.FILES[key])
        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, dict) else {}
        except (json.JSONDecodeError, OSError) as error:
            print(f"Storage read error ({key}): {error}")
            return {}

    def save(self, key, data):
        path = Path(self.FILES[key])
        try:
            with path.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except OSError as error:
            print(f"Storage write error ({key}): {error}")
            raise
