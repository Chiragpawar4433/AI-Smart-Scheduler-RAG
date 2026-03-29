from groq import Groq
import re
import json

client = Groq()

def parse_task(text):

    prompt = f"""
Extract task details.

Input:
{text}

Return JSON:
task
duration
deadline
priority
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role":"user","content":prompt}]
    )

    response_text = response.choices[0].message.content
    try:
        match = re.search(r'```(?:json)?\s*([\s\S]*?)```', response_text)
        if match:
            return json.loads(match.group(1))
        return json.loads(response_text)
    except Exception:
        return {}

import re


def parse_voice_task(text):

    duration = 60

    hour_match = re.search(r'(\d+)\s*hour', text)

    if hour_match:
        duration = int(hour_match.group(1)) * 60

    task_name = text.replace("for", "").strip()

    return {
        "task_name": task_name,
        "duration": duration
    }