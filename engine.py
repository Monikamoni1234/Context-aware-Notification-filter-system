# engine.py

from datetime import datetime

USER_MODE = "STUDY"

def get_context():
    hour = datetime.now().hour

    if 6 <= hour < 12:
        time = "MORNING"
    elif 12 <= hour < 18:
        time = "AFTERNOON"
    elif 18 <= hour < 23:
        time = "EVENING"
    else:
        time = "NIGHT"

    return {"time": time, "mode": USER_MODE}


def get_priority(notification):
    msg = notification["message"].lower()

    if any(word in msg for word in ["otp", "urgent", "call", "meeting"]):
        return "HIGH"

    if any(word in msg for word in ["hi", "hello", "where", "are you"]):
        return "MEDIUM"

    if any(word in msg for word in ["sale", "offer", "reel", "video"]):
        return "LOW"

    return "LOW"


def decide(context, priority):

    mode = context["mode"]

    if mode == "STUDY":
        if priority == "HIGH":
            return "ALLOW"
        elif priority == "MEDIUM":
            return "DELAY"
        else:
            return "BLOCK"

    if mode == "WORK":
        if priority in ["HIGH", "MEDIUM"]:
            return "ALLOW"
        else:
            return "DELAY"

    if mode == "SLEEP":
        return "ALLOW" if priority == "HIGH" else "BLOCK"

    return "ALLOW"