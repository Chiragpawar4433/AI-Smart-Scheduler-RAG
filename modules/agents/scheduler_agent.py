from modules.rag.retriever import retrieve_context
from modules.agents.memory_agent import get_user_habits
from modules.memory.schedule_history import save_schedule
from groq import Groq
import json
import re

client = Groq()

# def schedule_tasks(tasks, fixed_schedule):

#     # Combine tasks + fixed timetable for context retrieval
#     query = f"""
# Tasks:
# {tasks}

# Fixed Schedule:
# {fixed_schedule}
# """

#     context = retrieve_context(query)

#     prompt = f"""
# You are an AI Smart Scheduler.

# Fixed timetable (cannot be changed):
# {fixed_schedule}

# User tasks to schedule:
# {tasks}

# Additional productivity knowledge:
# {context}

# Create an optimized daily schedule.

# Rules:
# - Do NOT overlap fixed timetable
# - Respect task durations
# - Fill free time intelligently
# - Output MUST be in JSON format, as a list of dictionaries exactly like this:
# [
#   {{"start": "09:00", "end": "10:00", "task": "Task Name"}}
# ]
# """

#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[{"role": "user", "content": prompt}]
#     )

#     response_text = response.choices[0].message.content
#     try:
#         match = re.search(r'```(?:json)?\s*([\s\S]*?)```', response_text)
#         if match:
#             return json.loads(match.group(1))
#         return json.loads(response_text)
#     except Exception:
#         return []

def schedule_tasks(tasks, fixed_schedule):

    rag_context = retrieve_context(str(tasks))
    habit_context = get_user_habits()

    prompt = f"""
You are an intelligent AI scheduler.

Fixed timetable:
{fixed_schedule}

User Tasks:
{tasks}

Learned User Habits:
{habit_context}

Knowledge Context:
{rag_context}

Generate an optimized daily schedule.

Return ONLY JSON:
[
  {{"start":"HH:MM","end":"HH:MM","task":"Task Name"}}
]
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = response.choices[0].message.content
    try:
        match = re.search(r'```(?:json)?\s*([\s\S]*?)```', response_text)
        if match:
            schedule = json.loads(match.group(1))
        else:
            schedule = json.loads(response_text)
    except Exception:
        schedule = []

    # ⭐ Learning happens here
    if schedule:
        save_schedule(schedule, tasks)

    return schedule