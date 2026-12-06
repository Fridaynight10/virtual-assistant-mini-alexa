"""
datetime_utils.py
Uses Python's built-in datetime module to report current time and date.
"""
import datetime

def get_current_time(user_name):
    """Returns the formatted current time."""
    now = datetime.datetime.now()
    return f"Sure thing, {user_name}! It's currently {now.strftime('%I:%M %p')}."

def get_current_date(user_name):
    """Returns the formatted current date."""
    now = datetime.datetime.now()
    return f"Today is {now.strftime('%A, %B %d, %Y')}, {user_name}."
