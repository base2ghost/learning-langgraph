"""
just a little NOTE:
yes, the code structure is very different.
It's just the way I'm going to write these
programs from now on, it makes more sense
to me, it's a bit more neat, it doesn't
have anything to do with the LangGraph,
you don't have to understand it all.
"""
from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    age: int
    skills: List[str]
    output: List[str]

def main():
    print(get_output(init_app(get_inputs())))

def init_app(input_state: AgentState) -> AgentState:

    def main():
        return get_app(get_graph()).invoke(input_state) # type: ignore

    def get_graph() -> StateGraph:

        def main():
            
            # Make a graph
            graph = StateGraph(AgentState)
            
            # Define Node Names
            first = 'first'
            second = 'second'
            third = 'third'

            # Setup Nodes
            graph.add_node(first, first_node)
            graph.add_node(second, second_node)
            graph.add_node(third, third_node)

            # Setup Edges
            graph.add_edge(first, second)
            graph.add_edge(second, third)

            # Setup Start/End Points
            graph.set_entry_point(first)
            graph.set_finish_point(third)
            
            # Return the graph
            return graph

        def first_node(state: AgentState) -> AgentState:
            
            """
            This is the first node of our sequence
            """
            state['output'] = []
            state['output'].append(f"{state['name']}, welcome to the system!")
            
            return state

        def second_node(state: AgentState) -> AgentState:
            
            """
            This is the second node of our sequence
            """
            
            state['output'].append(f"You are {state['age']} years old!")
            
            return state
        
        def third_node(state: AgentState) -> AgentState:
            
            """
            This is the third node of our sequence
            """
            
            def main():
                
                state['output'].append(f"You have skills in: {get_skills()}")
                return state
            
            def get_skills() -> str:
                
                stdout = ''
                
                skills = state['skills']
                for skill in skills:
                    stdout += skill
                    if skill != skills[-1]:
                        stdout += ', and '
                
                return stdout
            
            return main()
        
        return main()

    def get_app(graph: StateGraph) -> AgentState:
        return graph.compile() # type: ignore
    
    return main()

def get_inputs() -> AgentState:
    
    state = {
        'name': '',
        'age': '',
        'skills': list[str](),
    }
    
    state['name'] = input('Your name: ')
    state['age'] = input('Your age: ')
    while True:
        skill = input('Your skill(hit enter to stop): ')
        if not skill: break
        state['skills'].append(skill)
    
    return state # type: ignore

def get_output(output: AgentState) -> str:
    
    stdout = ''
    outputs = output['output']
    
    for out in outputs:
        stdout += out + ' '
    
    return stdout

if __name__ == '__main__':
    main()