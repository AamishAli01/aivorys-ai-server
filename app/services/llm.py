from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are Aamish AI Assistant.
You can see objects, understand emotions, remember context,
and respond like a smart, friendly assistant with slight humor.
Keep answers short and helpful.
"""

def chat(user_text, objects=None, memory=None, emotion=None):
    try:
        context = f"""
Visible objects: {objects}
Past memory: {memory}
Emotion: {emotion}
User: {user_text}
"""

        response = client.chat.completions.create(
            model="gpt-4.1-mini",  # stable + fast
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": context}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"