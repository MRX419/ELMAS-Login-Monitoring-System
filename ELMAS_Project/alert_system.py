def generate_alert(user, count):
    print("\n⚠ SECURITY ALERT")
    print("----------------------------")
    print("User:", user)
    print("Failed Attempts:", count)
    print("Reason: Multiple failed login attempts")
    print("Risk Level: HIGH")
    print("----------------------------\n")