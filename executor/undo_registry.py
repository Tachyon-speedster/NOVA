import json
import os

LOG_FILE = "logs/action_log.json"

def log_action(action_name, undo_data):
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            json.dump([], f)

    with open(LOG_FILE, "r") as f:
        logs = json.load(f)

    logs.append({
        "action": action_name,
        "undo": undo_data
    })

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

def undo_last_action(action_registry):
    with open(LOG_FILE, "r") as f:
        logs = json.load(f)

    if not logs:
        print("Nothing to undo.")
        return

    last = logs.pop()

    undo_action = last["undo"].get("type")
    if undo_action in action_registry:
        action_registry[undo_action]()
        print("Undo successful.")

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)
