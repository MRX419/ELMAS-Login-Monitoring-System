from flask import Flask, render_template, redirect
import sqlite3
from datetime import datetime
import subprocess
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)


# 🔥 EMAIL FUNCTION
def send_email(user, attack):

    sender_email = "ds1147880@gmail.com"
    app_password = "hjxdcgppsnbhegns"
    receiver_email = "ds1147880@gmail.com"

    subject = "🚨 Security Alert - ELMAS"
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    body = f"""
    ALERT DETECTED!

    User   : {user}
    Attack : {attack}
    Time   : {current_time}

    Please take action immediately.
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()

        print("📧 Email Sent Successfully!")

    except Exception as e:
        print("❌ Email Failed:", e)


# 🔥 EMAIL ROUTE
@app.route("/send_email/<user>/<attack>")
def send_email_dashboard(user, attack):
    send_email(user, attack)
    return redirect(f"/logs?msg=sent&user={user}")


# 🔥 Initialize Database
def init_db():
    conn = sqlite3.connect("database/security_logs.db")
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS alerts")

    cursor.execute("""
    CREATE TABLE alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        ip TEXT,
        failed_attempts INTEGER,
        risk_level TEXT,
        attack_type TEXT,
        attack_time TEXT
    )
    """)

    conn.commit()
    conn.close()


# 🔥 GENERATE LOGS
@app.route("/generate_logs")
def generate_logs():
    subprocess.run(["python", "log_generator.py"])
    return redirect("/")


# 🔥 DASHBOARD
@app.route("/")
def dashboard():

    logs = []
    failed_attempts = {}
    ip_activity = {}

    with open("logs/system_logs.txt", "r") as file:
        lines = file.readlines()[-100:]

        for line in lines:
            parts = line.strip().split()

            if len(parts) == 5:
                timestamp = parts[0] + " " + parts[1]
                ip = parts[2]
                action = parts[3]
                user = parts[4]

                logs.append((timestamp, ip, action, user))

                if action == "login_failed":
                    failed_attempts[user] = failed_attempts.get(user, 0) + 1

                    if ip not in ip_activity:
                        ip_activity[ip] = set()

                    ip_activity[ip].add(user)

    alerts = []

    for user, count in failed_attempts.items():

        if count > 3:

            attack_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            last_ip = None
            for log in reversed(logs):
                if log[3] == user:
                    last_ip = log[1]
                    break

            if last_ip and len(ip_activity.get(last_ip, [])) > 2:
                attack_type = "Credential Stuffing"
                risk = "HIGH"

            elif count > 6:
                attack_type = "Burst Attack"
                risk = "HIGH"

            else:
                attack_type = "Brute Force Attack"
                risk = "HIGH"

            alerts.append((user, last_ip, count, risk, attack_type, attack_time))

            conn = sqlite3.connect("database/security_logs.db")
            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM alerts WHERE user=? AND ip=? AND failed_attempts=? AND risk_level=? AND attack_type=?",
                (user, last_ip, count, risk, attack_type)
            )

            if not cursor.fetchone():
                cursor.execute(
                    "INSERT INTO alerts (user, ip, failed_attempts, risk_level, attack_type, attack_time) VALUES (?, ?, ?, ?, ?, ?)",
                    (user, last_ip, count, risk, attack_type, attack_time)
                )

            conn.commit()
            conn.close()

    total_logs = len(logs)
    suspicious_users = len(alerts)
    alerts_generated = len(alerts)
    attack_counter = alerts_generated

    if alerts_generated == 0:
        threat_level = "SAFE"
    elif alerts_generated <= 2:
        threat_level = "MEDIUM"
    else:
        threat_level = "HIGH"

    return render_template(
        "dashboard.html",
        logs=logs,
        alerts=alerts,
        total_logs=total_logs,
        suspicious_users=suspicious_users,
        alerts_generated=alerts_generated,
        threat_level=threat_level,
        attack_counter=attack_counter
    )


# 🔥 FULL LOGS PAGE (FIXED)
@app.route("/logs")
def full_logs():

    logs = []
    failed_attempts = {}
    ip_activity = {}

    with open("logs/system_logs.txt", "r") as file:
        lines = file.readlines()[-200:]

        for line in lines:
            parts = line.strip().split()

            if len(parts) == 5:
                timestamp = parts[0] + " " + parts[1]
                ip = parts[2]
                action = parts[3]
                user = parts[4]

                logs.append((timestamp, ip, action, user))

                if action == "login_failed":
                    failed_attempts[user] = failed_attempts.get(user, 0) + 1

                    if ip not in ip_activity:
                        ip_activity[ip] = set()

                    ip_activity[ip].add(user)

    alerts = []

    # 🔥 SAME DETECTION LOGIC
    for user, count in failed_attempts.items():

        if count > 3:

            attack_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            last_ip = None
            for log in reversed(logs):
                if log[3] == user:
                    last_ip = log[1]
                    break

            if last_ip and len(ip_activity.get(last_ip, [])) > 2:
                attack_type = "Credential Stuffing"
                risk = "HIGH"

            elif count > 6:
                attack_type = "Burst Attack"
                risk = "HIGH"

            else:
                attack_type = "Brute Force Attack"
                risk = "HIGH"

            alerts.append((user, last_ip, count, risk, attack_type, attack_time))

    return render_template(
        "logs.html",
        logs=logs,
        alerts=alerts
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)