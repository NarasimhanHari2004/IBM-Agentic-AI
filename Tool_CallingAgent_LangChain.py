from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_classic.agents import create_tool_calling_agent
from langchain_classic.agents import AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
 
@tool
def attendance_tool(total_classes: int, attended_classes: int) -> str:
    """Calculate the attendance percentage of a student"""
    percentage = (attended_classes / total_classes) * 100
    return f"The attendance percentage is {percentage:.2f}%"
 
@tool
def marks_tool(mark1: int, mark2: int, mark3: int) -> str:
    """Calculate the average marks of a student"""
    total = mark1 + mark2 + mark3
    average = total / 3
    return f"Total Marks: {total}, Average Marks: {average:.2f}"
 
@tool
def cgpa_tool(grade1: float, grade2: float, grade3: float) -> str:
    """Calculates CGPA based on 3 subject grade points"""
    cgpa = (grade1 + grade2 + grade3) / 3
    return f"CGPA: {cgpa:.2f}"
 
tools = [attendance_tool, marks_tool, cgpa_tool]
 
llm = ChatOllama(model="qwen2.5:3b",    temperature=0)
 
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a Student Assistant.
            Use the available tools whenever required.
            Always provide clear answers.
            """
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)
print("=" * 50)
print("🎓 Student Assistant")
print("Type 'exit' to quit")
print("=" * 50)
 
while True:
 
    user_input = input("\nYou: ").strip()
 
    if user_input.lower() in ["exit", "quit"]:
        print("\nGoodbye!")
        break
 
    try:
        response = agent_executor.invoke(
            {"input": user_input}
        )
 
        print("\nAssistant:")
        print(response["output"])
 
    except Exception as e:
        print(f"\nError: {e}")
 