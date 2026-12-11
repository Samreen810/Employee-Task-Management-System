import logging
from functools import wraps
from config import LOG_FILE
from pathlib import Path

Path(LOG_FILE).parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(filename=LOG_FILE, level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")

def log_action(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        logging.info("Calling %s", function.__name__)
        try:
            result = function(*args, **kwargs)
            logging.info("%s completed", function.__name__)
            return result
        except Exception:
            logging.exception("%s failed", function.__name__)
            raise
    return wrapper
