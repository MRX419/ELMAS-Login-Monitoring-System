from flask import Flask, render_template, request
from datetime import datetime
import os

app = Flask(__name__)

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

LOG_FILE = "logs/system_logs.txt"


@app.route("/", methods=["GET", "POST"])
def login():

    message = ""
    status = ""

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        correct_user = "admin"
        correct_pass = "1234"

        ip = "192.168.1.250"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if username == correct_user and password == correct_pass:
            action = "login_success"
            message = "Login Successful"
            status = "success"
        else:
            action = "login_failed"
            message = "Login Failed"
            status = "error"

        # Write log (IMPORTANT → same format as dashboard expects)
        with open(LOG_FILE, "a") as file:
            file.write(f"{timestamp} {ip} {action} {username}\n")

    return render_template("login.html", message=message, status=status)


if __name__ == "__main__":
    app.run(port=5001, debug=True)