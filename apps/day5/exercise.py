from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    
    # Inputs
    numbers: List[int]
    operation: str
    answer: int
    
    # Standard Outputs
    output: List[str]

def main():
    print(get_output(init_app(get_inputs())))

def get_inputs() -> AgentState:
    
    state = {
        'numbers': [],
        'operation': str(),
    }
    
    ALLOWED_OPERATIONS = {
        '+',
        '-',
        '*',
        '/'
    }
    
    def main() -> AgentState:
        
        get_operation()
        get_numbers()
        
        return state # type: ignore
    
    def err(desc: str = 'Unknown Error.'):
        print(f'[ERROR] {desc}')
    
    def get_operation():
        
        while True:
            i = input('operation: ')
            if i not in ALLOWED_OPERATIONS:
                err('Wrong operation!')
                continue
            state['operation'] = i
            break
    
    def get_numbers():
        i = 0
        quit_option = 'q'
        while True:
            i += 1
            j = input(f'number {i} (type \'{quit_option}\' to stop): ')
            if j == quit_option: break
            if not j.isdigit():
                err('That\'s not a number!')
                continue
            state['numbers'].append(int(j))
    
    return main()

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
        mul_name = 'mul'
        div_name = 'div'
        router_name = 'router'
        output_name = 'output'
        
        def main():
            
            # Make a Graph
            graph = StateGraph(AgentState)

            # Setup Stations (Nodes)
            graph.add_node(add_name, add_node)
            graph.add_node(sub_name, sub_node)
            graph.add_node(mul_name, mul_node)
            graph.add_node(div_name, div_node)
            graph.add_node(output_name, output_node)
            graph.add_node(router_name, lambda state : state) # lambda here is just a "pass through" function

            # Setup Paths (Edges)
            graph.add_edge(START, router_name)
            graph.add_conditional_edges(
                
                router_name, # source
                router_node,
                {
                    # Edge: Node
                    add_name: add_name,
                    sub_name: sub_name,
                    mul_name: mul_name,
                    div_name: div_name
                }
            )
            graph.add_edge(add_name, output_name)
            graph.add_edge(sub_name, output_name)
            graph.add_edge(mul_name, output_name)
            graph.add_edge(div_name, output_name)
            graph.add_edge(output_name, END)
            
            # Return the graph
            return graph
        
        def router_node(state: AgentState) -> str: # type: ignore
            
            """
            This node decides which edge should run next
            """
            
            match state['operation']:
                
                case '+':
                    return 'add'
                
                case '-':
                    return 'sub'
                
                case '*':
                    return 'mul'
                
                case '/':
                    return 'div'
        
        def add_node(state: AgentState) -> AgentState:
            
            """
            This node adds the numbers
            """
            
            nums = state['numbers']
            state['answer'] = nums[0]
            for i in range(1, len(nums)):
                state['answer'] += nums[i]
        
            return state

        def sub_node(state: AgentState) -> AgentState:
            
            """
            This node subtracts the numbers
            """
            
            nums = state['numbers']
            state['answer'] = nums[0]
            for i in range(1, len(nums)):
                state['answer'] -= nums[i]
            return state

        def mul_node(state: AgentState) -> AgentState:
            
            """
            This node multiplies the numbers
            """
            
            nums = state['numbers']
            state['answer'] = nums[0]
            for i in range(1, len(nums)):
                state['answer'] *= nums[i]
        
            return state

        def div_node(state: AgentState) -> AgentState:
            
            """
            This node divides the numbers
            """
            
            nums = state['numbers']
            state['answer'] = nums[0]
            for i in range(1, len(nums)):
                state['answer'] /= nums[i] # type: ignore
        
            return state
        
        def output_node(state: AgentState) -> AgentState:
            
            """
            This node fills the output property in
            """
            # Initialize
            state['output'] = []
            
            # Add outputs
            numbers = ''
            nums = state['numbers']
            size = len(nums)
            for i in range(size):
                numbers += str(nums[i])
                if i+1 != size:
                    numbers += ' ' + state['operation'] + ' '
            state['output'].append(f"{numbers} = {state['answer']}")
            
            return state
        
        return main()

    def get_app(graph: StateGraph) -> AgentState:
        return graph.compile() # type: ignore
    
    return main()

if __name__ == '__main__':
    main()