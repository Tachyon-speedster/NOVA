from executor.action_registry import ALLOWED_ACTIONS
from executor.undo_manager import undo_last_action, log_action
from system.state_collector import collect_system_state


def handle_intent(intent, raw_input=None):
    print("DEBUG INTENT:", intent)

    # 🔥 HARD SYSTEM COMMANDS (bypass AI)
    if raw_input and raw_input.lower().startswith("undo"):
        undo_last_action(ALLOWED_ACTIONS)
        return

    if not intent:
        print("Invalid intent.")
        return

    # Response mode
    if "response" in intent:
        print(intent["response"])
        return

    action_type = intent.get("action")

    if action_type not in ALLOWED_ACTIONS:
        print("Action not allowed.")
        return

    # Conditional logic
    condition = intent.get("condition")
    if condition:
        system_state = collect_system_state()

        if "theme_not" in condition:
            if system_state["theme"] == condition["theme_not"]:
                print("Condition not met. No action needed.")
                return

    result = ALLOWED_ACTIONS[action_type](intent.get("params"))

    if result.get("status") == "success":
        log_action(action_type, result.get("undo"))

    print(f"Executed: {action_type}")
