from datetime import datetime
from config import USER_MODE

def get_time_context():
    hour = datetime.now().hour

    if 6 <= hour < 12:
        return "MORNING"
    elif 12 <= hour < 18:
        return "AFTERNOON"
    elif 18 <= hour < 23:
        return "EVENING"
    else:
        return "NIGHT"

def get_context():
    return {
        "time": get_time_context(),
        "mode": USER_MODE
    }