from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    values: List[int]
    operation: str
    # answer: int
    result: str

def calculator_node(state: AgentState) -> AgentState:
    
    """
    Simple calculator node
    """
    
    def calculate(values: List[int], operation: str) -> int | None:
        
        match operation:
            
            case '+':
                return sum(values)
            
            case '*':
                ans = 1
                for number in values:
                    ans *= number
                return ans
    
    # state['answer'] = 
    
    state['result'] = f"Hi {state['name']}, your answer is: {calculate(state['values'], state['operation'])}"
    
    return state

graph = StateGraph(AgentState)
calculator = 'calculator'

graph.add_node(calculator, calculator_node)

graph.set_entry_point(calculator)
graph.set_finish_point(calculator)

app = graph.compile()

# -----------------------------

result = app.invoke({'name': 'Jack Sparrow', 'values': [1, 2, 3, 4], 'operation': '*'})
print(result['result'])