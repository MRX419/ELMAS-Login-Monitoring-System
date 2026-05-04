log_file = "logs/system_logs.txt"

print("Reading system logs...\n")

with open(log_file, "r") as file:
    logs = file.readlines()

for log in logs:
    event = log.strip()
    print("Log Event:", event)