from datetime import datetime


def get_current_date() -> str:
    """
    Get the current date (day, month and year).
    """
    now = datetime.now()
    formatted_date = now.strftime("%d of %B, %Y")
    return formatted_date
