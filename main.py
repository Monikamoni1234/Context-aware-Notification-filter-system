# main.py

import tkinter as tk
from engine import get_context, get_priority, decide
import time

# Sample notifications
notifications = [
    {"app": "WhatsApp", "message": "Call me urgent"},
    {"app": "Instagram", "message": "New reel available"},
    {"app": "Bank", "message": "Your OTP is 987654"},
]

# -------------------------------
# RUN SYSTEM FUNCTION
# -------------------------------
def run_system():
    output_box.delete("1.0", tk.END)

    for notif in notifications:
        context = get_context()
        priority = get_priority(notif)
        decision = decide(context, priority)

        result = (
            f"App: {notif['app']}\n"
            f"Message: {notif['message']}\n"
            f"Priority: {priority}\n"
            f"Decision: {decision}\n"
            f"-----------------------------\n"
        )

        output_box.insert(tk.END, result)
        root.update()
        time.sleep(1)

# -------------------------------
# CHANGE MODE
# -------------------------------
def set_mode(mode):
    import engine
    engine.USER_MODE = mode
    status_label.config(text=f"Mode: {mode}")

# -------------------------------
# GUI DESIGN
# -------------------------------
root = tk.Tk()
root.title("Context-Aware Notification App")
root.geometry("500x500")

# Title
title = tk.Label(root, text="Notification Filter System", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Mode Buttons
frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Study Mode", command=lambda: set_mode("STUDY")).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Work Mode", command=lambda: set_mode("WORK")).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Sleep Mode", command=lambda: set_mode("SLEEP")).grid(row=0, column=2, padx=5)

# Status
status_label = tk.Label(root, text="Mode: STUDY", fg="blue")
status_label.pack(pady=10)

# Run Button
run_btn = tk.Button(root, text="Run Notification Filter", command=run_system, bg="green", fg="white")
run_btn.pack(pady=10)

# Output Box
output_box = tk.Text(root, height=15, width=60)
output_box.pack(pady=10)

# Start App
root.mainloop()