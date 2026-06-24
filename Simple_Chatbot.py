import ollama

print("Welcome to the Simple Chatbot! Type 'exit' to quit.")

message_count = 0

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print(f"\nGoodbye! You asked {message_count} questions.")
        break

    if not user_input:
        print("Please enter a message.\n")
        continue

    message_count += 1

    print("Chatbot is thinking...")

    response = ollama.chat(
        model="tinyllama",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    ai_reply = response["message"]["content"]
    print("Chatbot:", ai_reply, "\n")