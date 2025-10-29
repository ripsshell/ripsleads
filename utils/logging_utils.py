def audit_log(log_path, message):
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(message + "\n")
