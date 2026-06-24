from typing import TypedDict

from langgraph.graph import StateGraph
from langchain_ollama import ChatOllama

from rich.console import Console
from rich.panel import Panel


console = Console()

# Load LLM
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

# State
class SupportState(TypedDict):
    query: str
    category: str
    answer: str


# -------------------------
# Classification Node
# -------------------------
def classify(state: SupportState):

    prompt = f"""
You are a customer support classifier.

Classify the customer query into exactly ONE category.

Query:
{state["query"]}

Reply with ONLY one word:

billing
technical
general
"""

    result = llm.invoke(prompt)

    category = result.content.strip().lower()

    valid_categories = {
        "billing",
        "technical",
        "general"
    }

    if category not in valid_categories:
        category = "general"

    state["category"] = category

    console.print(
        f"[bold cyan]Classified as:[/bold cyan] {category.upper()}"
    )

    return state


# -------------------------
# Billing Agent
# -------------------------
def billing_agent(state: SupportState):

    prompt = f"""
You are a senior billing support specialist.

Customer Query:
{state["query"]}

Provide:
- Professional response
- Next steps
- Resolution timeline

Keep the answer concise and customer friendly.
"""

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state


# -------------------------
# Technical Agent
# -------------------------
def technical_agent(state: SupportState):

    prompt = f"""
You are an expert technical support engineer.

Customer Query:
{state["query"]}

Provide:
- Troubleshooting guidance
- Information needed from customer
- Expected resolution timeline

Keep the response concise.
"""

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state


# -------------------------
# General Agent
# -------------------------
def general_agent(state: SupportState):

    prompt = f"""
You are a customer support representative.

Customer Query:
{state["query"]}

Answer professionally and helpfully.

If information is unavailable,
politely ask the customer to contact support.
"""

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state


# -------------------------
# Router
# -------------------------
def router(state: SupportState):
    return state["category"]


# -------------------------
# Build Graph
# -------------------------
builder = StateGraph(SupportState)

builder.add_node("classify", classify)

builder.add_node("billing", billing_agent)
builder.add_node("technical", technical_agent)
builder.add_node("general", general_agent)

builder.set_entry_point("classify")

builder.add_conditional_edges(
    "classify",
    router,
    {
        "billing": "billing",
        "technical": "technical",
        "general": "general"
    }
)

builder.set_finish_point("billing")
builder.set_finish_point("technical")
builder.set_finish_point("general")

graph = builder.compile()


# -------------------------
# Test Queries
# -------------------------
test_queries = [
    "My payment failed yesterday and I was charged twice",
    "The application crashes every time I login",
    "What are your office hours?",
    "I need a refund for my subscription",
    "Password reset email never arrives",
    "Do you offer student discounts?"
]


# -------------------------
# Main
# -------------------------
if __name__ == "__main__":

    console.print(
        "\n[bold magenta]=== AI CUSTOMER SUPPORT ROUTER ===[/bold magenta]\n"
    )

    for query in test_queries:

        console.print(
            f"\n[bold white]Customer:[/bold white] {query}"
        )

        result = graph.invoke(
            {
                "query": query,
                "category": "",
                "answer": ""
            }
        )

        console.print(
            Panel(
                result["answer"],
                title=f"Response ({result['category'].upper()})",
                border_style="green"
            )
        )

    console.print(
        "\n[bold yellow]All queries routed successfully.[/bold yellow]"
    )