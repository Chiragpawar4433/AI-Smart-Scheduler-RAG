from modules.memory.user_memory import save_memory
from modules.memory.habit_engine import analyze_habits

def update_memory(task):

    save_memory(task)

    return "memory updated"



def get_user_habits():

    habits = analyze_habits()

    if not habits:
        return "No learned habits yet."

    text = "User Habit Preferences:\n"

    for task, hour in habits.items():
        text += f"- {task} preferred around {hour}:00\n"

    return text