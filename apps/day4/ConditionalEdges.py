from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    
    # Inputs
    num1: int
    num2: int
    operation: str
    answer: int
    
    # Standard Outputs
    output: List[str]

def main():
    print(get_output(init_app(get_inputs())))

def get_inputs() -> AgentState:
    
    state = {
        'num1': int(),
        'num2': int(),
        'operation': str(),
    }
    
    state['num1'] = int(input('num1: '))
    state['operation'] = input('operation: ')
    state['num2'] = int(input('num2: '))
    
    return state # type: ignore

def get_output(state_output: AgentState) -> str:
    
    stdout = ''
    outputs = state_output['output']
    
    for output in outputs:
        stdout += output + ' '
    
    return stdout

def init_app(input_state: AgentState) -> AgentState:

    def main():
        return get_app(get_graph()).invoke(input_state) # type: ignore

    def get_graph() -> StateGraph:

        # Define Node Names
        add_name = 'add'
        sub_name = 'sub'
        router_name = 'router'
        output_name = 'output'
        
        def main():
            
            # Make a Graph
            graph = StateGraph(AgentState)

            # Setup Stations (Nodes)
            graph.add_node(add_name, add_node)
            graph.add_node(sub_name, sub_node)
            graph.add_node(output_name, output_node)
            graph.add_node(router_name, lambda state: state) # lambda here is just a "pass through" function

            # Setup Paths (Edges)
            graph.add_edge(START, router_name)
            graph.add_conditional_edges(
                
                router_name, # source
                router_node, # type: ignore
                {
                    # Edge: Node
                    add_name: add_name,
                    sub_name: sub_name
                }
            )
            graph.add_edge(add_name, output_name)
            graph.add_edge(sub_name, output_name)
            graph.add_edge(output_name, END)
            
            # Return the graph
            return graph

        def add_node(state: AgentState) -> AgentState:
            
            """
            This node adds the two numbers
            """
            
            state['answer'] = state['num1'] + state['num2']
        
            return state

        def sub_node(state: AgentState) -> AgentState:
            
            """
            This node subtracts the two numbers
            """
            
            state['answer'] = state['num1'] - state['num2']
        
            return state

        def router_node(state: AgentState) -> str: # type: ignore
            
            """
            This node decides which edge should run next
            """
            
            match state['operation']:
                
                case '+':
                    return 'add'
                
                case '-':
                    return 'sub'
        
        def output_node(state: AgentState) -> AgentState:
            
            """
            This node fills the output property in
            """
            # Initialize
            state['output'] = []
            
            # Add outputs
            state['output'].append(f"{state['num1']} {state['operation']} {state['num2']} = {state['answer']}")
            
            return state
        
        return main()

    def get_app(graph: StateGraph) -> AgentState:
        return graph.compile() # type: ignore
    
    return main()

if __name__ == '__main__':
    main()