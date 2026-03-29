import json
import os
from datetime import datetime

HISTORY_FILE = "data/schedule_history.json"


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r") as f:
        return json.load(f)


def save_schedule(schedule, tasks):

    history = load_history()

    history.append({
        "timestamp": datetime.now().isoformat(),
        "tasks": tasks,
        "schedule": schedule
    })

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)