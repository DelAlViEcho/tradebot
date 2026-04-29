import sys
import datetime

# Flexible import: works when run directly or imported via app.py
try:
    from config.user_settings import user_settings
except ImportError:
    from .user_settings import user_settings

def log_change(user, field, old_value, new_value):
    timestamp = datetime.datetime.now().isoformat()
    with open("audit_log.txt", "a") as f:
        f.write(f"{timestamp} | {user} changed {field} from {old_value} to {new_value}\n")

def edit_risk_limit(user, new_limit):
    if user not in user_settings:
        print(f"User {user} not found.")
        return
    old_limit = user_settings[user]["risk_limit"]
    user_settings[user]["risk_limit"] = new_limit
    log_change(user, "risk_limit", old_limit, new_limit)
    print(f"{user}'s risk limit updated to {new_limit}")

def load_config(path="config/config_dev.yaml"):
    """
    Placeholder loader so app.py can call load_config.
    Extend this to parse YAML/JSON as needed.
    """
    return {"user_settings": user_settings}

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 bot_settings.py <user> <new_limit>")
        sys.exit(1)
    user, new_limit = sys.argv[1], int(sys.argv[2])
    edit_risk_limit(user, new_limit)

