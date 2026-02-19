import json
import os

LOG_FILE = "logs/action_log.json"


# ================================
# LOG ACTION
# ================================
def log_action(action_name, undo_data):
    if not undo_data:
        return

    if not os.path.exists("logs"):
        os.makedirs("logs")

    # Load existing logs
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)
            except:
                logs = []
    else:
        logs = []

    # Append new action
    logs.append({
        "action": action_name,
        "undo": undo_data
    })

    # Save back
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)


# ================================
# UNDO LAST ACTION
# ================================
def undo_last_action(action_registry):
    if not os.path.exists(LOG_FILE):
        print("No valid undo action found.")
        return

    with open(LOG_FILE, "r") as f:
        try:
            logs = json.load(f)
        except:
            logs = []

    if not logs:
        print("No valid undo action found.")
        return

    last = logs.pop()

    undo_data = last.get("undo")
    if not undo_data:
        print("No valid undo action found.")
        return

    action_name = undo_data.get("action")
    params = undo_data.get("params")

    if action_name not in action_registry:
        print("Undo action not recognized.")
        return

    # Execute undo without logging again
    action_registry[action_name](params)

    # Save updated log
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)

    print("Undo successful.")

