from alert_system import generate_alert
log_file = "logs/system_logs.txt"

failed_attempts = {}

with open(log_file, "r") as file:
    logs = file.readlines()

for log in logs:
    event = log.strip().split()

    if len(event) == 2:
        action = event[0]
        user = event[1]

        if action == "login_failed":
            if user not in failed_attempts:
                failed_attempts[user] = 0

            failed_attempts[user] += 1

# Check for suspicious activity
for user, count in failed_attempts.items():
    if count > 3:
        generate_alert(user, count)