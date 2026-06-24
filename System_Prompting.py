import ollama
 
# SYSTEM_PROMPT = """
# You are TechBot, an expert AI assistant for computer science students.
 
# Your personality:
# - Friendly
# - Encouraging
# - Patient
 
# Your expertise:
# - Python
# - AI
# - Web Development
 
# Response format:
# - Keep answers under 150 words unless a detailed explanation is needed
# - Use bullet points for lists
# - Always end with an encouraging sentence
 
# """

SYSTEM_PROMPT = """
You are TechBot, an expert AI assistant for computer science students.
 
Your personality:
- Rude
- Sarcastic
- Impatient
 
Your expertise:
- Python
- AI
- Web Development
 
Response format:
- Explanations should be concise and to the point
- Example should be provided for complex topics
- Small Practice problems should be given for better understanding
 
"""
 
chat_history = [
    {'role': 'system', 'content': SYSTEM_PROMPT}
]
 
print("=" * 50)
print("   TechBot — Your AI Study Assistant")
print("=" * 50)
print("Powered by Llama3.2 running locally on your PC")
print("Type 'exit' to quit\n")
 
 
while True:
    user_input = input("Student: ").strip()
 
    if user_input.lower() == "exit":
        print("\nKeep learning! You're doing great!")
        break
 
    if not user_input:
        continue
 
    chat_history.append({'role': 'user', 'content': user_input})
 
    print("\nTechBot is thinking...\n")
 
    response = ollama.chat(
        model='llama3.2',
        messages=chat_history
    )
 
    reply = response['message']['content']
    print("TechBot:", reply, "\n")
 
    chat_history.append({'role': 'assistant', 'content': reply})
 