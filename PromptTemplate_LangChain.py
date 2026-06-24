from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
llm = ChatOllama(model="qwen2.5:3b")
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {domain} engineer. Be concise."),
    ("human", "Explain {topic} with a real-world example.")
])
 
formatted = prompt.format_messages(
    domain="AI",
    topic="ReAct agent pattern"
)
 
# for msg in formatted:
#     print(f"[{msg.type.upper()}] {msg.content}")

# LangChain expression language

chain = prompt | llm
response = chain.invoke(
    { "domain": "AI",
      "topic": "ReAct agent pattern"
    }
)
print(response.content)
 