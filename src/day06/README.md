## Day 6 — Building Loops and Iterative Workflows

Today I learned how to make a LangGraph workflow repeat itself instead of simply following a sequence of nodes and stopping.

The tutorial introduced looping through conditional edges. I then used that concept to build a number-guessing game where the graph repeatedly generates guesses, evaluates them, and adjusts its search range until it wins or runs out of attempts.

### What I learned

- **Loops:** A graph can execute the same node multiple times instead of following a strictly linear sequence.
- **Conditional routing:** A routing function can decide whether execution should continue looping or exit the graph.
- **State persistence:** Values modified by one iteration remain available to subsequent iterations.
- **Dynamic state updates:** A node can return only the fields it wants to update instead of returning the entire state.
- **Iterative problem-solving:** Multiple nodes can cooperate across repeated executions to gradually solve a problem.

### Tutorial implementation — A simple loop

The tutorial's example introduces a graph with two nodes:

- `greeting_node()` — Updates the user's name with a greeting and initializes a counter.
- `random_node()` — Generates a random number between 0 and 10, appends it to the numbers list, and increments the counter.

A conditional function called `should_loop()` determines whether the graph should execute `random_node()` again.

If the counter is less than 5, it returns `'loop'`. Otherwise, it returns `'exit'`.

### Graph architecture

```text
START
  |
  v
greeting
  |
  v
random <---------+
  |              |
  v              |
should_loop      |
  |              |
  +-- loop ------+
  |
  +-- exit --> END
```
The important thing here is that random_node can execute repeatedly without creating multiple copies of the same node.
My exercise — Building a Number Guessing Game
I decided to apply the looping concept to a more interesting problem: a number-guessing game.

Instead of simply generating random numbers a fixed number of times, I wanted the graph to keep guessing a hidden number, evaluate each guess, and adjust its search boundaries based on the result.

The game uses a range from 1 to 20 and allows a maximum of 7 attempts.
State structure
I created an AgentState containing:
Property	Type	Purpose
player_name	str	Player's name
number	int	Hidden number to guess
guesses	List[int]	Previously generated guesses
attempts	int	Number of attempts used
max_attempts	int	Maximum allowed attempts
lower_bound	int	Current lower search boundary
upper_bound	int	Current upper search boundary
won	bool	Whether the game has been won

How the graph works
I divided the game into five main nodes/functions:

1. setup_node() — Initialize the game

Initializes the game variables, creates an empty guesses list, sets the attempt limit to 7, defines the initial range (1–20), and generates the hidden number.

2. guess_node() — Generate a guess

Generates a random number within the current boundaries, avoiding numbers that have already been guessed.

The guess is appended to the guesses list, and the attempt counter is incremented.

3. hint_node() — Evaluate the guess

This is where the interesting logic happens.

The node compares the latest guess with the hidden number:
- If the guess is correct, it returns {'won': True}.
- If the maximum number of attempts has been reached, it returns {'won': False}.
- If the guess is too small, it increases the lower boundary.
- Otherwise, it decreases the upper boundary.
An interesting detail: this node returns dictionaries containing only the state fields that need updating, rather than returning the entire state.

4. router_node() — Decide what happens next

The router checks the game state and returns one of three possible routes:
- 'win' — The number has been guessed correctly.
- 'lose' — The maximum number of attempts has been reached.
- 'guess' — Another attempt is needed.
5. win_node() — Finish successfully

Sets the won flag to True before the graph terminates.
Graph architecture
```
              START
                 |
                 v
             setup_node
                 |
                 v
             guess_node <---------+
                 |                |
                 v                |
              hint_node           |
                 |                |
                 v                |
             router_node          |
                 |                |
          +------+------+         |
          |      |      |         |
          v      v      v         |
        win    lose    guess ------+
          |      |
          v      v
         END    END
```
What changed architecturally?
Compared to Day 5, this introduces another level of control over graph execution:
1. Loops instead of one-time execution: Nodes can be revisited whenever the routing logic decides another iteration is necessary.
2. Stateful iterations: Each guess modifies the shared state, allowing the next iteration to work with previous results.
3. Dynamic search boundaries: The graph narrows its search range after every unsuccessful guess.
4. Multiple termination conditions: The workflow can terminate because the game was won or because the attempt limit was reached.
5. Partial state updates: The hint_node() demonstrates that nodes can return only the state fields they need to update.
The graph is no longer just branching into different paths. It can repeatedly execute a workflow, evaluate its progress, and decide what to do next.