import ollama
import json
import os

print("=" * 45)
print("Chatbot with Memory")
print("=" * 45)
print("I remember our conversation!")
print("Commands: exit | history | clear\n")

MEMORY_FILE = "memory.json"
MAX_MESSAGES = 20

# Load previous memory
if os.path.exists(MEMORY_FILE):
    try:
        with open(MEMORY_FILE, "r") as f:
            chat_history = json.load(f)
    except:
        chat_history = []
else:
    chat_history = []

message_count = 0

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print(f"\nGoodbye! You asked {message_count} questions.")
        break

    if not user_input:
        print("Please type a message.\n")
        continue

    if user_input.lower() == "history":
        print("\n===== Chat History =====")
        if not chat_history:
            print("No history available.")
        else:
            for i, msg in enumerate(chat_history, 1):
                role = "You" if msg["role"] == "user" else "AI"
                print(f"{i}. {role}: {msg['content'][:80]}")
        print("========================\n")
        continue

    if user_input.lower() == "clear":
        chat_history = []

        if os.path.exists(MEMORY_FILE):
            os.remove(MEMORY_FILE)

        print("Memory cleared.\n")
        continue

    message_count += 1

    chat_history.append({
        "role": "user",
        "content": user_input
    })

    # Keep only recent messages
    if len(chat_history) > MAX_MESSAGES:
        chat_history = chat_history[-MAX_MESSAGES:]

    print("\n[Thinking...]\n")

    try:
        response = ollama.chat(
            model="llama3.2",
            messages=chat_history
        )

        ai_reply = response["message"]["content"]

        print(f"Chatbot: {ai_reply}\n")

        chat_history.append({
            "role": "assistant",
            "content": ai_reply
        })

        # Save memory
        with open(MEMORY_FILE, "w") as f:
            json.dump(chat_history, f, indent=2)

        print(f"[Question #{message_count}]\n")

    except Exception as e:
        print(f"Error: {e}\n")