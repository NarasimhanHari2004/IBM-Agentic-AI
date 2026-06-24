from datetime import datetime
from typing import List

from pydantic import BaseModel

from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings

from langchain_core.prompts import ChatPromptTemplate

from langchain_community.vectorstores import FAISS

from langchain_classic.agents import (
    create_tool_calling_agent,
    AgentExecutor
)

# ==================================
# MODEL
# ==================================

llm = ChatOllama(
    model="qwen2.5:3b"
)

# ==================================
# LOAD VECTOR DB
# ==================================

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_db = FAISS.load_local(
    "hr_vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

# ==================================
# TOOLS
# ==================================

@tool
def experience_calculator(
    start_year: int
) -> str:
    """Calculate candidate experience from start year"""

    years = datetime.now().year - start_year

    return f"{years} years"


@tool
def candidate_score_checker(
    experience: int
) -> str:
    """Calculate candidate score based on years of experience"""

    if experience > 5:
        return "10/10"

    elif experience > 3:
        return "7/10"

    elif experience > 0:
        return "5/10"

    return "0/10"


@tool
def eligibility_checker(
    skills: str
) -> str:
    """Check candidate eligibility"""

    required = {
        "python",
        "sql",
        "git"
    }

    candidate = {
        skill.strip().lower()
        for skill in skills.split(",")
    }

    missing = required - candidate

    if not missing:
        return "Eligible"

    return (
        "Not Eligible. Missing: "
        + ", ".join(missing)
    )


@tool
def company_policy_search(
    question: str
) -> str:
    """Search company HR documents"""

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
Answer ONLY from the provided context.

Context:
{context}

Question:
{question}
"""

    result = llm.invoke(prompt)

    return result.content


@tool
def interview_questions(
    skills: str
) -> str:
    """Generate 5 interview questions based on skills"""

    prompt = f"""
Generate 5 interview questions for:

{skills}

Return as numbered points.
"""

    result = llm.invoke(prompt)

    return result.content


# ==================================
# TOOLS LIST
# ==================================

tools = [
    experience_calculator,
    candidate_score_checker,
    eligibility_checker,
    company_policy_search,
    interview_questions
]

# ==================================
# PROMPT
# ==================================

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an HR Recruitment Assistant.

You can:
1. Calculate experience
2. Calculate candidate score
3. Check candidate eligibility
4. Search company HR policies
5. Generate interview questions

IMPORTANT:

If the user asks about:
- leave policy
- notice period
- working hours
- holidays
- company policy
- job description
- reimbursement
- benefits

Always use company_policy_search.

If the user asks about candidate score,
use candidate_score_checker.

Use tools whenever necessary.
"""
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

# ==================================
# AGENT
# ==================================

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

# ==================================
# STRUCTURED OUTPUT
# ==================================

class Candidate(BaseModel):
    name: str
    experience: int
    skills: List[str]


structured_llm = llm.with_structured_output(
    Candidate
)

# ==================================
# CHAT LOOP
# ==================================

print("=" * 60)
print("HR RECRUITMENT ASSISTANT")
print("=" * 60)

while True:

    user_input = input("\nYou : ")

    if user_input.lower() == "exit":
        print("\nGoodbye!")
        break

    # ==================================
    # RESUME PARSING
    # ==================================

    if user_input.lower().startswith("resume:"):

        resume = user_input.replace(
            "resume:",
            "",
            1
        ).strip()

        try:

            candidate = structured_llm.invoke(
                f"""
Extract the following information.

Return:
- name
- experience (integer years)
- skills (list)

Resume:

{resume}
"""
            )

            score = candidate_score_checker.invoke(
                {
                    "experience": candidate.experience
                }
            )

            eligibility = eligibility_checker.invoke(
                {
                    "skills": ",".join(candidate.skills)
                }
            )

            print("\nCandidate Details")
            print("-" * 40)
            print("Name        :", candidate.name)
            print("Experience  :", candidate.experience)
            print("Skills      :", ", ".join(candidate.skills))
            print("Eligibility :", eligibility)
            print("Score       :", score)

        except Exception as e:

            print("\nError parsing resume:")
            print(str(e))

        continue

    # ==================================
    # AGENT EXECUTION
    # ==================================

    try:

        response = agent_executor.invoke(
            {
                "input": user_input
            }
        )

        print(
            "\nAssistant:",
            response["output"]
        )

    except Exception as e:

        print(
            "\nError:",
            str(e)
        )