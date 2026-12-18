## Day 07 — Local Conversational Agent

The `agent.ipynb` notebook builds a simple one-node LangGraph chatbot using a local Ollama model.

It keeps the conversation as a sequence of `HumanMessage` and `AIMessage` objects and saves that sequence to `conversation_history.json`. On startup, the notebook loads the saved messages so the conversation can continue across sessions.

Available chat commands:

- `:save` — Save the current conversation.
- `:load` — Reload the saved conversation.
- `:quit` or `stop` — Save and exit the chat loop.

Conversation history is stored locally in `conversation_history.json`.
