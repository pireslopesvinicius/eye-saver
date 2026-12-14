from datetime import datetime


def is_day():
    now = datetime.now()
    now_hours = now.hour + now.minute / 60

    if now_hours >= 6 and now_hours <= 18:
        return True

    return False

def is_night():
    return not is_day()