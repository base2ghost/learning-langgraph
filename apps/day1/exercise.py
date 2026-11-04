"""
Day 1 — LangGraph exercise
A single-node graph that takes a name from the state and produces
a personalized affirmation message.

Graph flow:
    START -> affirmation -> END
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
        name (str): The person's name to be affirmed.
        message (str): The affirmation message produced by the node.
    """
    name: str
    message: str


# ---------------------------------------------------------------------
# Nodes
# ---------------------------------------------------------------------
def affirmation_node(state: AgentState) -> AgentState:
    """
    Builds a personalized affirmation using the `name` in the state
    and stores it in `message`.

    Args:
        state (AgentState): Current graph state containing `name`.

    Returns:
        AgentState: Updated state with the affirmation in `message`.
    """
    state["message"] = (
        f"{state['name']}, you're doing an AMAZING job learning LangGraph!"
    )
    return state


# ---------------------------------------------------------------------
# Build the graph
# ---------------------------------------------------------------------
graph = StateGraph(AgentState)

# Node name (used for wiring and debugging)
affirmation = "affirmation"

# Register the node
graph.add_node(affirmation, affirmation_node)

# Wire edges: START -> affirmation -> END
graph.add_edge(START, affirmation)
graph.add_edge(affirmation, END)

# Compile into a runnable app
app = graph.compile()


# ---------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------
if __name__ == "__main__":
    result = app.invoke({"name": "Pouria"})
    print(result["message"])