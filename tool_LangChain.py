from langchain.tools import tool
from langchain_ollama import ChatOllama
 
llm = ChatOllama(model="qwen2.5:3b")
 
@tool
def multiply(a: int, b: int) -> int:
    """Multiplies two integers."""
    return a * b
 
result = multiply.invoke({
    "a": 10,
    "b": 20
})
 
response = llm.invoke(f"What is the result of multiplying 10 and 20?")
print(result)
print(response)