
## Day 4 — Conditional Routing and Building a Calculator

Today I learned how to make a LangGraph workflow choose between different execution paths depending on the input.

Until now, my graphs mostly followed a predefined sequence. This time, I introduced conditional edges, which allow the graph to decide which node should execute next.

I used this concept to build a calculator that can perform different arithmetic operations.

### What I learned

- `START` and `END` can be used to explicitly define the beginning and end of a graph.
- `add_conditional_edges()` allows a graph to select its next node based on a routing function.
- A routing function can inspect the shared state and return the name of the next node.
- The conditional edge mapping connects the router's return value to an actual graph node.
- Different execution paths can converge on a shared node afterward.
- A pass-through node can preserve the state while serving as a routing point in the graph.

### Tutorial implementation — A two-operation calculator

The tutorial's example accepts two numbers and an operation, then routes execution to the appropriate arithmetic node.

Our state contains:

| Property    | Type        | Purpose             |
| ----------- | ----------- | ------------------- |
| `num1`      | `int`       | First number        |
| `num2`      | `int`       | Second number       |
| `operation` | `str`       | Requested operation |
| `answer`    | `int`       | Calculation result  |
| `output`    | `List[str]` | Formatted output    |

The graph contains four nodes:

- `router` — Determines which arithmetic operation should run.
- `add` — Adds the two numbers.
- `sub` — Subtracts the second number from the first.
- `output` — Formats the calculation result.

The router node itself uses a simple pass-through lambda:

```python
lambda state: state
```

The actual routing decision happens inside `router_node()`, which examines `state['operation']` and returns either `'add'` or `'sub'`.

### Graph architecture

```text
             START
                |
                v
              router
                |
          Conditional
           /       \
          v         v
        add         sub
          \         /
           v       v
             output
                |
                v
               END
```

**Example input:**

```python
{
    'num1': 10,
    'num2': 5,
    'operation': '+'
}
```

**Output:**

```text
10 + 5 = 15
```

### My exercise — Building a multi-number calculator

I decided to extend the tutorial's calculator instead of just copying it.

This time, I wanted to accept an arbitrary list of numbers and support four operations:

- `+` — Addition
- `-` — Subtraction
- `*` — Multiplication
- `/` — Division

I also implemented input validation so users cannot enter an unsupported operation or a non-integer value through the terminal interface.

### What changed in my exercise?

**1. Dynamic input collection**

Instead of asking for exactly two numbers, the program keeps accepting numbers until the user enters `q`.

**2. Operation validation**

I created an `ALLOWED_OPERATIONS` set containing the four supported operators. The input function keeps asking until a valid operation is supplied.

**3. Four arithmetic nodes**

I expanded the graph with four separate processing nodes:

- `add_node()` — Adds all numbers.
- `sub_node()` — Subtracts subsequent numbers from the first.
- `mul_node()` — Multiplies all numbers.
- `div_node()` — Divides the first number by each subsequent number.

**4. Conditional routing**

The router checks the selected operation and returns the corresponding node name.

**5. Shared output node**

Regardless of which arithmetic node executes, the graph eventually reaches the same `output_node()`. This node formats the expression and its answer.

### My exercise's graph architecture

```text
                    START
                       |
                       v
                    router
                       |
                 Conditional
              /      |      |      \
             v       v      v       v
           add      sub    mul      div
              \      |      |      /
               \     |      |     /
                v    v      v    v
                    output
                       |
                       v
                      END
```

### Example

**Input:**

```text
operation: *
number 1: 2
number 2: 3
number 3: 4
number 4: q
```

**Output:**

```text
2 * 3 * 4 = 24
```

### What changed architecturally?

Compared to Day 3, this is a pretty significant change:

1. **Conditional execution:** The graph no longer needs to execute every node in a fixed sequence.
2. **Routing logic:** A dedicated routing function decides which path to take.
3. **Branching workflows:** Different nodes can handle different responsibilities, depending on the input.
4. **Converging paths:** All arithmetic branches lead to the same output node.
5. **Reusable architecture:** Adding another operation mostly involves adding another processing node and updating the routing logic.

This is where LangGraph starts getting particularly interesting. Instead of simply connecting functions together, we can build workflows that make decisions about what happens next.

### Things to improve

There are a few edge cases I still need to handle:

- Prevent an empty list of numbers from reaching the calculator nodes.
- Handle division by zero.
- Support negative numbers in the input validator.
- Correct the `answer` type annotation: division produces a `float`, so declaring it as `int` isn't accurate.
- Handle unsupported operations in the routing function instead of allowing it to return `None`.