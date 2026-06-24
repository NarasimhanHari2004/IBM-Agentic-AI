from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import (
    AgentExecutor,
    create_tool_calling_agent,
)

# ==========================================================
# TOOLS
# ==========================================================

@tool
def attendance_calculator(total_classes: int, attended_classes: int) -> str:
    """
    Calculate attendance percentage and exam eligibility.
    """
    percentage = (attended_classes / total_classes) * 100

    if percentage >= 75:
        status = "Eligible for Exam"
    else:
        status = "Not Eligible for Exam"

    return (
        f"Attendance Percentage: {percentage:.2f}%\n"
        f"Status: {status}"
    )


@tool
def result_calculator(
    mark1: float,
    mark2: float,
    mark3: float,
    mark4: float,
    mark5: float
) -> str:
    """
    Calculate average marks, grade and pass/fail status.
    """

    average = (mark1 + mark2 + mark3 + mark4 + mark5) / 5

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    status = "Pass" if average >= 50 else "Fail"

    return (
        f"Average Marks: {average:.2f}\n"
        f"Grade: {grade}\n"
        f"Result: {status}"
    )


@tool
def fee_balance_calculator(
    total_course_fee: float,
    amount_paid: float
) -> str:
    """
    Calculate pending course fee.
    """

    pending = total_course_fee - amount_paid

    return f"Pending Fee Amount: ₹{pending:.2f}"


@tool
def library_fine_calculator(delayed_days: int) -> str:
    """
    Calculate library fine.
    Fine = ₹5 × delayed days.
    """

    fine = delayed_days * 5

    return f"Library Fine Amount: ₹{fine}"


@tool
def hostel_fee_calculator(
    monthly_hostel_fee: float,
    months_stayed: int
) -> str:
    """
    Calculate total hostel fee.
    """

    total_fee = monthly_hostel_fee * months_stayed

    return f"Total Hostel Fee: ₹{total_fee:.2f}"


# ==========================================================
# BONUS TOOL
# ==========================================================

students = {
    "101": {
        "name": "Kannan",
        "department": "CSE",
        "year": 3
    },
    "102": {
        "name": "Rahul",
        "department": "ECE",
        "year": 2
    },
    "103": {
        "name": "Priya",
        "department": "IT",
        "year": 4
    }
}


@tool
def student_information(student_id: str) -> str:
    """
    Retrieve student details using student ID.
    """

    student = students.get(student_id)

    if not student:
        return "Student ID not found."

    return (
        f"Student ID: {student_id}\n"
        f"Name: {student['name']}\n"
        f"Department: {student['department']}\n"
        f"Year: {student['year']}"
    )


# ==========================================================
# LLM
# ==========================================================

llm = ChatOllama(
    model="llama3.2:latest",
    temperature=0
)


# ==========================================================
# TOOLS LIST
# ==========================================================

tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information
]


# ==========================================================
# PROMPT
# ==========================================================

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an AI College Assistant.

Your responsibilities:
1. Identify student requests.
2. Choose the correct tool automatically.
3. Call multiple tools if needed.
4. Provide clear consolidated responses.
            """
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)


# ==========================================================
# AGENT
# ==========================================================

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


# ==========================================================
# TEST CASES
# ==========================================================

queries = [
    "I attended 72 classes out of 90. Am I eligible for exams?",

    "My marks are 95, 90, 88, 91 and 87. What is my grade?",

    "My course fee is 50000 and I have paid 35000. How much fee is pending?",

    "I returned a library book 8 days late. What is the fine amount?",

    "Hostel fee is 6000 per month and I stayed for 5 months. Calculate my hostel fee.",

    """
    I attended 80 classes out of 100.
    My marks are 90, 85, 88, 92 and 95.
    My course fee is 60000 and I paid 45000.

    Provide:
    1. Attendance Status
    2. Grade
    3. Pending Fee
    """,

    "Get student details for ID 101"
]


for i, query in enumerate(queries, start=1):
    print("\n" + "=" * 70)
    print(f"QUERY {i}")
    print("=" * 70)

    response = agent_executor.invoke(
        {"input": query}
    )

    print("\nFINAL ANSWER:")
    print(response["output"])