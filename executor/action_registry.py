import subprocess
from system.state_collector import collect_system_state, get_theme


# ================================
# ACTION: SET THEME
# ================================

def set_theme(params):
    if not params or "theme" not in params:
        return {"status": "missing_theme"}

    theme = params["theme"]

    if theme not in ["prefer-dark", "default"]:
        return {"status": "invalid_theme"}

    # Get current theme for undo
    current_theme = get_theme()

    # If already same theme, skip safely
    if current_theme == theme:
        return {"status": "no_change"}

    # Apply theme
    subprocess.run([
        "gsettings",
        "set",
        "org.gnome.desktop.interface",
        "color-scheme",
        theme
    ])

    return {
        "status": "success",
        "undo": {
            "action": "set_theme",
            "params": {
                "theme": current_theme
            }
        }
    }


# ================================
# ACTION: REPORT SYSTEM STATE
# ================================

def report_system_state(params=None):
    state = collect_system_state()

    print("System State:")
    for key, value in state.items():
        print(f"{key}: {value}")

    return {"status": "reported"}


# ================================
# ALLOWED ACTIONS REGISTRY
# ================================

ALLOWED_ACTIONS = {
    "set_theme": set_theme,
    "report_system_state": report_system_state,
}





