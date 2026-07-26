# Python Calculator

A command-line calculator built in Python. Supports eight operations, keeps a history of every calculation, and validates input along the way.

## Features

- **Operations:** addition, subtraction, multiplication, division, power, square root, modulus, floor division
- **Input validation** — non-numeric input is caught and the user is asked to try again
- **Error handling** — division by zero and square roots of negative numbers raise clear, specific errors instead of crashing
- **History** — every calculation is stored during the session; view it all at once when you're done
- **Menu-driven loop** — keeps running until you choose to stop

## How to run

```bash
python calculator.py
```

You'll see a menu like this:

```
===== Python Calculator =====
Available Operations
+    Addition
-    Subtraction
*    Multiplication
/    Division
**   Power
sqrt Square Root
%    Modulus
//   Floor Division
```

Type the symbol for the operation you want (e.g. `+`, `**`, `sqrt`) and follow the prompts. Note that `sqrt` only asks for one number, since square root only needs a single operand.

## Example

```
Choose an operation: +, -, *, /, **, sqrt, %, //: +
Input first number: 4
Input second number: 5
9.0
Continue? (y/n): n
Do you want to view your history: yes
4.0 + 5.0 = 9.0
```

## What I practiced building this

- A **dictionary of functions** (`operations`) to map operator symbols to the function that handles them, instead of a long `if`/`elif` chain
- Writing small, single-purpose functions with docstrings and consistent style
- Raising specific exceptions (`ZeroDivisionError`, `ValueError`) with clear messages, rather than letting the program crash with a generic traceback
- Catching `ValueError` from `float()` conversion to handle non-numeric input gracefully
- Building and appending to a **history list**, then looping through it to display results — including handling `sqrt`, which only has one operand, differently from the two-operand operations
- The `if __name__ == "__main__":` guard, so the module can be imported without auto-running the calculator

A real bug came up early: `sqrt` was originally squeezed into the same two-argument shape as every other operation, which crashed since `math.sqrt()` only takes one number. Fixing it meant giving `sqrt` its own single-argument function and branching the input/history logic to handle it separately — a good reminder that not every operation fits the same template.

## Design notes

- History is only shown once, at the end of the session, rather than after every single calculation — a deliberate choice to avoid interrupting the flow with a repetitive prompt.
- If the program is closed or interrupted mid-session (e.g. Ctrl+C) before answering "Continue?", the history view is skipped. This is an accepted limitation for a simple CLI tool at this stage rather than something handled.

## Planned improvements

- A GUI built with **Tkinter**, planned as part of a broader pass to add GUIs across several of my beginner Python projects
- Possibly saving calculation history to a file so it persists between runs

## Tech

- Python 3.10
- Standard library only (`math`)