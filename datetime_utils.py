"""datetime_utils.py - Date and time reporting.

Uses Python's built-in datetime module to read the system clock.
"""

from datetime import datetime


def get_current_time(now=None):
    """Return a sentence with the current time, e.g. "It's currently 3:45 PM."

    `now` can be passed in for testing; otherwise the real clock is used.
    """
    now = now or datetime.now()
    clock = now.strftime("%I:%M %p").lstrip("0")  # drop the leading zero: 03:45 -> 3:45
    return f"It's currently {clock}."


def get_current_date(now=None):
    """Return a sentence with today's date, e.g. "Today is Thursday, 19 November 2026."."""
    now = now or datetime.now()
    return f"Today is {now.strftime('%A')}, {now.day} {now.strftime('%B %Y')}."


def get_current_hour(now=None):
    """Return the current hour (0-23); used by the rule-based recommendation demo."""
    now = now or datetime.now()
    return now.hour
