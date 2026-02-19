import subprocess
import psutil


def get_theme():
    result = subprocess.run(
        ["gsettings", "get", "org.gnome.desktop.interface", "color-scheme"],
        capture_output=True,
        text=True
    )
    return result.stdout.strip().replace("'", "")


def get_running_processes(limit=10):
    processes = []
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            processes.append(proc.info['name'])
        except Exception:
            pass
    return list(set(processes))[:limit]


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    mem = psutil.virtual_memory()
    return {
        "total_gb": round(mem.total / (1024**3), 2),
        "used_percent": mem.percent
    }


def collect_system_state():
    return {
        "theme": get_theme(),
        "cpu_usage": get_cpu_usage(),
        "memory": get_memory_usage(),
        "running_apps": get_running_processes()
    }
