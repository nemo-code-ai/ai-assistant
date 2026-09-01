from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

print("AI Assistant")
print("Type 'exit' to quit.\n")

conversation_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye")
        break

    conversation_history.append({"role": "user", "parts": [{"text": user_input}]})

    response = client.models.generate_content(
        model="gemini-3.6-flash", contents=conversation_history
    )

    print(f"\nAI: {response.text}\n")

    conversation_history.append({"role": "model", "parts": [{"text": response.text}]})
