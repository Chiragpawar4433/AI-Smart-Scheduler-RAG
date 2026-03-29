from groq import Groq
import base64
import json
import re

client = Groq()

def parse_timetable(image_file):

    image_bytes = image_file.read()

    b64 = base64.b64encode(image_bytes).decode()

    response = client.chat.completions.create(

        model="meta-llama/llama-4-scout-17b-16e-instruct",

        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """
Extract timetable information.

Return JSON format like:
[
 {day:"Monday", start_time:"9:00", end_time:"10:00", subject:"Math"},
 {day:"Monday", start_time:"10:00", end_time:"11:00", subject:"DBMS"}
]
"""
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{getattr(image_file, 'type', 'image/jpeg')};base64,{b64}"
                        },
                    },
                ],
            }
        ],
    )

    response_text = response.choices[0].message.content
    try:
        match = re.search(r'```(?:json)?\s*([\s\S]*?)```', response_text)
        if match:
            return json.loads(match.group(1))
        return json.loads(response_text)
    except Exception:
        return []