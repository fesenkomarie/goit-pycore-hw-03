from datetime import datetime


def get_days_from_today(date_str: str) -> int:
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return None

    today = datetime.today().date()
    return (today - target_date).days




