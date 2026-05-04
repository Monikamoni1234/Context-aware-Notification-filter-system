def get_priority(notification):
    msg = notification["message"].lower()
    app = notification["app"].lower()

    # HIGH priority
    if any(word in msg for word in ["otp", "urgent", "call", "meeting"]):
        return "HIGH"

    # MEDIUM priority (real conversations)
    if any(word in msg for word in ["hi", "hello", "where", "are you", "call me"]):
        return "MEDIUM"

    # LOW priority (promotions / spam)
    if any(word in msg for word in ["sale", "offer", "reel", "like", "follow"]):
        return "LOW"

    return "LOW"