from collections import defaultdict
from modules.memory.schedule_history import load_history


def analyze_habits():

    history = load_history()

    habit_counter = defaultdict(list)

    for entry in history:

        schedule = entry["schedule"]

        for item in schedule:
            task = item["task"]
            start = item["start"]

            hour = int(start.split(":")[0])

            habit_counter[task].append(hour)

    habits = {}

    for task, hours in habit_counter.items():
        avg_hour = sum(hours) / len(hours)
        habits[task] = round(avg_hour)

    return habits