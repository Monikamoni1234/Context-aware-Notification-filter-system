# app.py

from flask import Flask, render_template_string, request

app = Flask(__name__)

# Sample notifications including WhatsApp spam numbers
notifications = [
    {"app": "WhatsApp", "message": "Call me urgent", "number": "+919876543210"},  # Spam
    {"app": "WhatsApp", "message": "Hi where are you?", "number": "+919876543211"},  # Non-spam
    {"app": "Instagram", "message": "New reel available", "number": "+918123456789"},  # Spam
    {"app": "Bank", "message": "Your OTP is 123456", "number": "+917654321098"},  # Critical
    {"app": "Gmail", "message": "Meeting at 5 PM", "number": "+919112223334"},  # Normal
    {"app": "YouTube", "message": "New video uploaded", "number": "+917998877665"}  # Spam
]

# Simulated Truecaller spam dataset
spam_data = [
    {"number": "+919876543210", "spam": True, "type": "Spam WhatsApp"},
    {"number": "+918123456789", "spam": True, "type": "Instagram Spam"},
    {"number": "+917998877665", "spam": True, "type": "YouTube Telemarketing"}
]

# HTML template
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Smart Notification Filter</title>
    <style>
        body {
            font-family: Arial;
            background: linear-gradient(to right, #667eea, #764ba2);
            color: white;
            text-align: center;
        }
        .container {
            background: white;
            color: black;
            width: 60%;
            margin: auto;
            padding: 20px;
            border-radius: 15px;
        }
        .btn {
            padding: 10px 20px;
            background: #28a745;
            border: none;
            color: white;
            border-radius: 8px;
            cursor: pointer;
        }
        .card {
            margin: 10px;
            padding: 12px;
            border-radius: 10px;
            color: white;
            font-size: 15px;
        }
        .ALLOW { background: #28a745; }
        .BLOCK { background: #dc3545; }
        .DELAY { background: #ffc107; color: black; }
    </style>
</head>
<body>

<h1>📱 Context-Aware Notification System</h1>

<div class="container">

<form method="POST">
    <h3>Select Important Apps:</h3>

    <input type="checkbox" name="apps" value="WhatsApp"> WhatsApp <br>
    <input type="checkbox" name="apps" value="Instagram"> Instagram <br>
    <input type="checkbox" name="apps" value="Gmail"> Gmail <br>
    <input type="checkbox" name="apps" value="YouTube"> YouTube <br>
    <input type="checkbox" name="apps" value="Bank"> Bank <br><br>

    <button class="btn" type="submit">▶ Apply Filter</button>
</form>

<hr>

{% if show_results %}
    <h3>Filtered Notifications</h3>

    {% for n in results %}
    <div class="card {{n.decision}}">
        <b>{{n.app}}</b><br>
        Message: {{n.message}}<br>
        {% if n.app.lower() == "whatsapp" %}
        Number: {{n.number}}<br>
        {% endif %}
        Priority: {{n.priority}}<br>
        Decision: {{n.decision}}
    </div>
    {% endfor %}
{% endif %}

</div>

</body>
</html>
"""

# Helper functions
def is_spam(number, app):
    """Check if a number is spam"""
    for entry in spam_data:
        if entry["number"] == number and entry.get("spam", False):
            return True
    return False

def get_priority(notif, selected_apps_lower):
    app = notif["app"].lower()
    msg = notif["message"].lower()
    
    # Bank OTP / transaction → HIGH always
    if app == "bank" and ("otp" in msg or "debited" in msg or "credited" in msg or "transaction" in msg or "balance" in msg):
        return "HIGH"
    
    # WhatsApp spam → LOW priority
    if app == "whatsapp" and is_spam(notif["number"], app):
        return "LOW"
    
    # Boost priority for user-selected apps
    if app in selected_apps_lower:
        return "HIGH"
    
    # Default priority
    return "MEDIUM"

def decide(priority):
    """Decision based on priority"""
    if priority == "HIGH":
        return "ALLOW"
    elif priority == "MEDIUM":
        return "DELAY"
    else:
        return "BLOCK"

# Flask route
@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    show_results = False

    if request.method == "POST":
        show_results = True
        selected_apps = request.form.getlist("apps")
        selected_apps_lower = [app.lower() for app in selected_apps]

        for notif in notifications:
            priority = get_priority(notif, selected_apps_lower)
            decision = decide(priority)

            results.append({
                "app": notif["app"],
                "message": notif["message"],
                "number": notif["number"],  # Only displayed for WhatsApp in template
                "priority": priority,
                "decision": decision
            })

    return render_template_string(HTML, results=results, show_results=show_results)

if __name__ == "__main__":
    app.run(debug=True)