"""
Day 1 — LangGraph basics
A minimal LangGraph example with one node that takes a state,
modifies it, and returns it.

Graph flow:
    START -> greeter -> END
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# ---------------------------------------------------------------------
# State schema
# ---------------------------------------------------------------------
class AgentState(TypedDict):
    """
    The shared state passed between nodes in the graph.

    Attributes:
        message (str): The message that nodes read from / write to.
    """
    message: str


# ---------------------------------------------------------------------
# Nodes
# ---------------------------------------------------------------------
def greeting_node(state: AgentState) -> AgentState:
    """
    Simple node that adds a greeting to the state's message.

    Reads the existing message, prepends "Hey " and appends a question,
    then returns the updated state.

    Args:
        state (AgentState): Current graph state containing `message`.

    Returns:
        AgentState: Updated state with the greeting applied.
    """
    state["message"] = f"Hey {state['message']}, How is your day going?"
    return state


# ---------------------------------------------------------------------
# Build the graph
# ---------------------------------------------------------------------
graph = StateGraph(AgentState)

# Node name (used for wiring and debugging)
greeter = "greeter"

# Register the node
graph.add_node(greeter, greeting_node)

# Wire edges: START -> greeter -> END
graph.add_edge(START, greeter)
graph.add_edge(greeter, END)

# Compile into a runnable app
app = graph.compile()


# ---------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------
if __name__ == "__main__":
    result = app.invoke({"message": "Bob"})
    print(result["message"])