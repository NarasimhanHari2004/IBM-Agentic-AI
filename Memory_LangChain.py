from langchain_core.chat_history import InMemoryChatMessageHistory
 
chat_history = InMemoryChatMessageHistory()
chat_history.add_user_message("Hi")
chat_history.add_ai_message("Hello")
chat_history.add_user_message("Hi")
chat_history.add_ai_message("Hello")
 
print(chat_history.messages)

# Always stored in RAM, not persisted to disk. Useful for testing and debugging.
