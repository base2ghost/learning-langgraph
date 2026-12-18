
## Day 5 — Refining the Conditional Calculator

Today was entirely dedicated to an exercise. No new tutorial section this time.

I revisited my Day 4 calculator and expanded it into a more complete interactive program. The main idea was to combine conditional routing with dynamic input collection, input validation, and arithmetic operations that can handle multiple numbers.

### What I worked on

- **Dynamic input collection:** Instead of accepting exactly two numbers, the program keeps collecting numbers until the user enters `q`.
- **Input validation:** Added checks to prevent unsupported operations and non-integer inputs.
- **Four arithmetic operations:** Implemented addition, subtraction, multiplication, and division.
- **Conditional routing:** Used `add_conditional_edges()` to send execution to the appropriate arithmetic node based on the selected operation.
- **Shared output node:** All four operation nodes converge on the same `output_node()`, which formats the final expression and result.

### Graph architecture

The graph follows this structure:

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
      \       |      |      /
       \      |      |     /
             output
                |
                v
               END
```
How it works
1. The program asks the user to select an operation.
2. It collects numbers until the user enters q.
3. The router examines the selected operation and chooses the corresponding node.
4. The selected node performs the calculation on the entire list of numbers.
5. The shared output node constructs the arithmetic expression and displays the answer.
Example:
```
operation: *
number 1: 2
number 2: 3
number 3: 4
number 4: q

2 * 3 * 4 = 24
```
What I learned
This exercise helped me understand how conditional routing can be used to build a more flexible workflow.

Instead of creating separate graphs for different operations, I can reuse the same graph structure and let the router determine which processing node should execute.

The interesting part is that all those different execution paths eventually converge on one shared output node.
Things to improve
- Handle empty number lists.
- Prevent division by zero.
- Support negative numbers in input validation.
- Change the answer type to accommodate floating-point division results.
- Add a fallback for unsupported routing operations.