from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    age: int
    result: List[str]

def first_node(state: AgentState) -> AgentState:
    
    """
    This is the first node of our sequence
    """
    state['result'] = []
    state['result'].append(f"Hi {state['name']}!")
    
    return state

def second_node(state: AgentState) -> AgentState:
    
    """
    This is the second node of our sequence
    """
    
    state['result'].append(f"You are {state['age']} years old!")
    
    return state

graph = StateGraph(AgentState)
first = 'first'
second = 'second'

graph.add_node(first, first_node)
graph.add_node(second, second_node)
graph.add_edge(first, second)

graph.set_entry_point(first)
graph.set_finish_point(second)

app = graph.compile()

results = app.invoke({'name': 'Pouria', 'age': 21}) # type: ignore
for result in results['result']:
    print(result, end=' ')
print()