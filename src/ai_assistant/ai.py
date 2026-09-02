import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = [
    {
        "role": "system",
        "content": "Your name is Stel v1.0. You are a helpful AI assistant.",
    }
]


def get_ai_response(conversation_history):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b", messages=conversation_history
    )
    return response.choices[0].message.content


def start_conversation():
    return [SYSTEM_PROMPT]
