import time

def generate_notifications():
    notifications = [
        {"app": "WhatsApp", "message": "Hey call me urgent"},
        {"app": "Instagram", "message": "New reel uploaded"},
        {"app": "Bank", "message": "Your OTP is 567890"},
        {"app": "YouTube", "message": "New video recommendation"},
    ]

    for notif in notifications:
        yield notif
        time.sleep(1)  # simulate real-time arrival