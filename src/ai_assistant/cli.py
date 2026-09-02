from ai_assistant.ai import get_ai_response, start_conversation


def main():
    print("Stel v1.5")
    print("Type 'exit' to leave conversation.\n")

    conversation_history = start_conversation()

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("Goodbye")
            break

        conversation_history.append({"role": "user", "input": user_input})

        ai_reply = get_ai_response(conversation_history)
        print(f"Stel v1.5: {ai_reply}")

        conversation_history.append({"role": "assistant", "input": ai_reply})


if __name__ == "__main__":
    main()
