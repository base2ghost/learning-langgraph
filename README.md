# Learning LangGraph — Daily Log

A public log of me learning AI engineering, one day at a time. I’m starting with LangGraph and will keep adding daily notes, code, and lessons learned.

**Repository:** [base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)  
**Tutorial I’m following:** [YouTube — LangGraph tutorial](https://www.youtube.com/watch?v=jGg_1h0qzaM)

More days will be added as I go.

---

## Day 1 — Learning LangGraph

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

### Code

Check out the code here:  
[github.com/base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)

---