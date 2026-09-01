import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("Stel v1.0")
print("Type 'exit' to quit.\n")

conversation_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    conversation_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b", messages=conversation_history
    )

    ai_reply = response.choices[0].message.content

    print(f"\nStel v1.0: {ai_reply}\n")

    conversation_history.append({"role": "assistant", "content": ai_reply})
