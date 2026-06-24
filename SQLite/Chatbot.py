from typing import TypedDict, Annotated
import sqlite3
import os

from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages
from langgraph.checkpoint.sqlite import SqliteSaver

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from rich.console import Console
from rich.panel import Panel


# ==========================================
# Console
# ==========================================
console = Console()

# ==========================================
# LLM
# ==========================================
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.3
)

# ==========================================
# Database
# ==========================================
DB_PATH = "memory.db"

# ==========================================
# State
# ==========================================
class ChatState(TypedDict):
    messages: Annotated[list, add_messages]


# ==========================================
# Chat Node
# ==========================================
def chat_node(state: ChatState):

    system_message = SystemMessage(
        content="""
You are a helpful and friendly AI assistant.

You have access to the full conversation history.
Remember previous messages naturally and refer to them when relevant.
Provide concise and useful answers.
"""
    )

    messages = [system_message] + state["messages"]

    response = llm.invoke(messages)

    return {
        "messages": [
            AIMessage(content=response.content)
        ]
    }


# ==========================================
# Build Graph with SQLite Memory
# ==========================================
def build_graph_with_memory(db_path: str):

    builder = StateGraph(ChatState)

    builder.add_node("chat", chat_node)

    builder.set_entry_point("chat")
    builder.set_finish_point("chat")

    conn = sqlite3.connect(
        db_path,
        check_same_thread=False
    )

    memory = SqliteSaver(conn)

    graph = builder.compile(
        checkpointer=memory
    )

    return graph


# ==========================================
# Show Database Tables
# ==========================================
def show_db_info(db_path: str):

    if not os.path.exists(db_path):
        console.print(
            "[yellow]Database file does not exist yet.[/yellow]"
        )
        return

    try:
        conn = sqlite3.connect(db_path)

        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table';"
        )

        tables = cursor.fetchall()

        console.print("\n[bold cyan]SQLite Tables[/bold cyan]")

        for table in tables:
            console.print(f"• {table[0]}")

        conn.close()

    except Exception as e:
        console.print(
            f"[red]Database Error: {e}[/red]"
        )


# ==========================================
# Main
# ==========================================
if __name__ == "__main__":

    console.print(
        "\n[bold magenta]=== Persistent Memory AI (SQLite) ===[/bold magenta]"
    )

    console.print(
        f"[dim]Database: {os.path.abspath(DB_PATH)}[/dim]"
    )

    console.print(
        "\n[cyan]Enter a Thread ID (Press Enter for default 'user_001')[/cyan]"
    )

    thread_input = console.input(
        "[bold cyan]Thread ID: [/bold cyan]"
    ).strip()

    thread_id = thread_input if thread_input else "user_001"

    console.print(
        f"\n[green]Using thread:[/green] [bold]{thread_id}[/bold]"
    )

    console.print(
        "[dim]Type 'quit' to exit.[/dim]"
    )

    graph = build_graph_with_memory(DB_PATH)

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    while True:

        user_input = console.input(
            "\n[bold cyan]You:[/bold cyan] "
        ).strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":

            console.print(
                f"\n[yellow]Conversation saved to {DB_PATH}[/yellow]"
            )

            show_db_info(DB_PATH)

            break

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=user_input)
                ]
            },
            config=config
        )

        ai_response = result["messages"][-1]

        console.print(
            Panel(
                ai_response.content,
                title=f"Assistant ({thread_id})",
                border_style="green"
            )
        )

        console.print(
            f"[dim]Memory File: {os.path.abspath(DB_PATH)}[/dim]"
        )