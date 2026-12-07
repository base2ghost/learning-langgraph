# Learning LangGraph — Daily Log

A public log of me learning AI engineering, one day at a time. I’m starting with LangGraph and will keep adding daily notes, code, and lessons learned.

**Repository:** [base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)  
**Tutorial I’m following:** [YouTube — LangGraph tutorial](https://www.youtube.com/watch?v=jGg_1h0qzaM)

More days will be added as I go.

---

### Code

Check out the tutorial implementation and my calculator exercise here:  
[github.com/base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)

---

## Day 1 — Getting Started

This is Day 1 of me learning AI — well, more specifically, learning frameworks that help with AI engineering. I’m following the tutorial above and posting my progress for public learning.

### What is LangGraph?

From the official description:

> “It balances agent control with agency. Designs agents that reliably handle complex tasks. It’s an agent runtime and low-level orchestration framework.”

Basically, you build graphs where each node represents a task. I got an A+ in Data Structures, so I should be good :D

### What I did today

- Woke up at 7 AM and started learning on my 4 GB RAM laptop.
- Watched the tutorial. I’d usually suggest a full-body workout before this, but that wasn’t part of my routine today.
- The video starts with some theory, which is fine, but if I were teaching, I’d probably get to the code sooner.
- Learned the basics of creating a single node that connects from `START` to `END`.
- Learned that when you run the program, it runs a method based on the variables available in the `AgentState` object.
- `AgentState` is a `TypedDict` class that can contain several properties for the agent to work with.
- The video suggested writing descriptions inside node methods using triple double quotes — docstrings, I think. I don’t really care about the name; I just code. This matters because we’ll eventually connect an LLM to the graph, and it’ll understand what each node does based on those descriptions.

---

## Day 2 — Working with Multiple Inputs and State

Today I started working with more complex state structures and learned how to handle multiple inputs inside a LangGraph node.

Instead of passing just one message to the graph, I experimented with passing different types of information, processing them together, and returning a result.

### What I learned

- You can define multiple properties inside `AgentState`, each with its own data type.
- `List[int]` lets us define a field that contains a list of integers.
- A node can access multiple properties from the shared state and use them together.
- Learned about `set_entry_point()` and `set_finish_point()`, which provide a straightforward way to define where graph execution starts and finishes.
- The graph can process an input state, modify it, and return the updated state through `app.invoke()`.
- Started experimenting with Python's `match-case` statement to implement different operations inside a node.

### Tutorial implementation — Processing multiple inputs

The tutorial's example takes a list of numbers and a name, calculates their sum, and generates a personalized response.

Our state now contains three properties:

| Property | Type        | Purpose            |
| -------- | ----------- | ------------------ |
| `values` | `List[int]` | Numbers to process |
| `name`   | `str`       | User's name        |
| `result` | `str`       | Generated response |

The `process_values()` node reads the information from the state, calculates the sum using Python's built-in `sum()` function, and stores the result in the `result` field.

For example:

**Input:**

```python
{
    'values': [1, 2, 3, 4],
    'name': 'Pouria'
}
```

**Output:**

```text
Hi there Pouria! Your sum is 10
```

### My exercise — Building a simple calculator

I decided to take the tutorial's example a little further.

Instead of having a node that always calculates the sum, I wanted to build a simple calculator that could perform different operations depending on the input.

I added an `operation` field to the state and created a nested `calculate()` function inside my `calculator_node()`.

Using Python's `match-case`, I implemented two operations:

- `+` — Adds all the numbers together using `sum()`.
- `*` — Multiplies all the numbers together using a loop.

The calculator now accepts a name, a list of numbers, and an operation, then generates a personalized response containing the answer.

**Example input:**

```python
{
    'name': 'Jack Sparrow',
    'values': [1, 2, 3, 4],
    'operation': '*'
}
```

**Expected output:**

```text
Hi Jack Sparrow, your answer is: 24
```

### What changed architecturally?

Compared to Day 1, there are a few interesting differences:

1. **More complex state:** We're no longer limited to a single string. Our state can contain multiple properties with different data types.
2. **More flexible nodes:** A node can now use multiple pieces of information to perform its task.
3. **Conditional logic:** The calculator demonstrates how a node can make decisions based on the state it receives.
4. **Simpler graph wiring:** Instead of manually connecting `START` and `END` using edges, we used `set_entry_point()` and `set_finish_point()`.

The graph still has only one node, but that node is becoming more capable.

---

### Code

Check out the tutorial implementation and my calculator exercise here:  
[github.com/base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)

---

**More days to come. One step closer to becoming an AI Engineer.** 🚀
