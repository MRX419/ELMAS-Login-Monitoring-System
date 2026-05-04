import random
from datetime import datetime

log_file = "logs/system_logs.txt"

users = ["user1", "user2", "user3", "admin", "guest"]

ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30",
    "10.0.0.5",
    "172.16.0.2"
]

print("🚀 Generating small batch logs...\n")

# 🔥 IMPORTANT → append mode
with open(log_file, "a") as file:

    # 🔹 NORMAL LOGS (3–4)
    for _ in range(random.randint(3, 4)):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user = random.choice(users)
        ip = random.choice(ips)

        event = random.choices(
            ["login_success", "login_failed"],
            weights=[7, 3]
        )[0]

        log_entry = f"{timestamp} {ip} {event} {user}"
        file.write(log_entry + "\n")

        print("Normal:", log_entry)

    # 🔥 ATTACK PHASE (random type)
    attack_type = random.choice(["burst", "credential", "brute"])

    print(f"\n⚠ ATTACK ({attack_type.upper()})\n")

    # 🔴 BURST ATTACK
    if attack_type == "burst":
        attack_user = random.choice(users)
        attack_ip = random.choice(ips)

        for _ in range(3):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"{timestamp} {attack_ip} login_failed {attack_user}"
            file.write(log_entry + "\n")

            print("🔥 Burst:", log_entry)

    # 🔴 CREDENTIAL ATTACK
    elif attack_type == "credential":
        attack_ip = random.choice(ips)
        target_users = random.sample(users, 2)

        for target_user in target_users:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"{timestamp} {attack_ip} login_failed {target_user}"
            file.write(log_entry + "\n")

            print("⚠ Credential:", log_entry)

    # 🔴 BRUTE FORCE
    else:
        attack_user = random.choice(users)
        attack_ip = random.choice(ips)

        for _ in range(3):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"{timestamp} {attack_ip} login_failed {attack_user}"
            file.write(log_entry + "\n")

            print("⚠ Brute:", log_entry)

print("\n✅ Batch logs added!")