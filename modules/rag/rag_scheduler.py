from groq import Groq
from modules.rag.vector_store import retrieve_documents

client = Groq()

def generate_schedule(user_query):

    context = retrieve_documents(user_query)

    prompt = f"""
User context:

{context}

User request:
{user_query}

Generate 4 optimized schedules.

1 Study Focused
2 Balanced
3 Productivity Optimized
4 Stress Free

Include time blocks and breaks.
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content