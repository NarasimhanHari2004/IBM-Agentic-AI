from typing import TypedDict
from langgraph.graph import StateGraph, END

#State
class SupportState(TypedDict):
    query: str
    intent: str
    priority: str
    response: str

#Priority
def check_priority(state: SupportState):
    query = state["query"]

    if "urgent" in query.lower():priority = "HIGH"
    else: priority = "LOW"

    return {"priority": priority}


#Intent
def detect_intent(state: SupportState):
    query = state["query"]

    if "track" in query.lower(): intent = "track"
    elif "refund" in query.lower(): intent = "refund"
    else: intent = "unknown"

    return {"intent": intent}


#Routing
def route(state: SupportState):
    return state["intent"]

#Tracking
def track_order(state: SupportState):
    return {
        "response": "Your order has been shipped and it will arrive tomorrow."
    }

#Refund
def refund_order(state: SupportState):
    return {
        "response": "Your refund request has been initiated successfully."
    }

#Unknown
def unknown_request(state: SupportState):
    return {
        "response": "Sorry, I can only help with tracking or refund requests."
    }

# Create Graph
builder = StateGraph(SupportState)

# Add Nodes
builder.add_node("check_priority", check_priority)
builder.add_node("detect_intent", detect_intent)
builder.add_node("track_order", track_order)
builder.add_node("refund_order", refund_order)
builder.add_node("unknown_request", unknown_request)

# Entry Point
builder.set_entry_point("check_priority")

# Sequential Edge
builder.add_edge(
    "check_priority",
    "detect_intent"
)

# Conditional Routing
builder.add_conditional_edges(
    "detect_intent",
    route,
    {
        "track": "track_order",
        "refund": "refund_order",
        "unknown": "unknown_request"
    }
)

# End Edges
builder.add_edge(
    "track_order",
    END
)

builder.add_edge(
    "refund_order",
    END
)

builder.add_edge(
    "unknown_request",
    END
)

# Compile Graph
graph = builder.compile()

# Run Workflow
result = graph.invoke({
    "query": "URGENT! I want to track my order."
})

# Print Result
print("\nCustomer Support Response")
print("=" * 50)

print(f"Query     : {result['query']}")
print(f"Priority  : {result['priority']}")
print(f"Intent    : {result['intent']}")
print(f"Response  : {result['response']}")

print("=" * 50)