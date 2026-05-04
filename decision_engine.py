def decide(context, priority):

    mode = context["mode"]

    if mode == "STUDY":
        if priority == "HIGH":
            return "ALLOW"
        elif priority == "MEDIUM":
            return "DELAY"   # not blocked!
        else:
            return "BLOCK"

    if mode == "SLEEP":
        return "ALLOW" if priority == "HIGH" else "BLOCK"

    if mode == "WORK":
        if priority in ["HIGH", "MEDIUM"]:
            return "ALLOW"
        else:
            return "DELAY"

    return "ALLOW"