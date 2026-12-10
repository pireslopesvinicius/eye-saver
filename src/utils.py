from datetime import datetime


def is_day():
    now = datetime.now()
    if now.hour >= 6 and now.hour <= 18:
        return True

    return False

def is_night():
    return not is_day()