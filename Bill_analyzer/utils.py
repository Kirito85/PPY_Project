import re
from exceptions import InvalidBillFormat

def log_action(func):
    def wrapper(*args, **kwargs):
        print(f"Log Running: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

def validate_date(date):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise InvalidBillFormat(f"Invalid date format: {date}")

