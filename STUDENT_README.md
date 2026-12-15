# My calculator submission

Joyce Rhee — IS 218

## Setup, run, and test

From the project folder on macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the calculator:

```bash
python -m calculator
```

Run the tests with the coverage check:

```bash
python -m pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

## Example conversation

```text
> add 5 3
8.0
> multiply -2 2.5
-5.0
> divide 1 0
Cannot divide by zero
> add x 3
Invalid number
> hello
Unknown command: hello. Try add, subtract, multiply, divide, history, or exit.
> history
add 5 3 = 8.0
multiply -2 2.5 = -5.0
> exit
Goodbye
```

The failed division is not saved in history. Pressing Ctrl+D (end of input) also ends the program cleanly.

## Static, class, and instance methods

- **Static methods:** `Operations.add`, `subtract`, `multiply`, and `divide` only use the two numbers passed in. They don't need `self` or `cls`, so they are marked `@staticmethod`.
- **Class method:** `Calculation.create()` is a `@classmethod`. It receives `cls`, which is the class that called it, and builds a new object of that class. Calling `ArithmeticCalculation.create(5, 3, Operations.add)` makes an `ArithmeticCalculation`.
- **Instance methods:** `ArithmeticCalculation.execute()` uses `self.a`, `self.b`, and `self.operation` from that specific calculation object. `CalculateCommand.execute()` and `HistoryCommand.execute()` are also instance methods because they use their own stored calculation and history.

## Factory, Command, and Strategy

- **Strategy:** the `operations` dictionary in `cli.py` maps each command name to a function like `Operations.add`. The chosen function is the strategy that does the math.
- **Factory:** `ArithmeticCalculation.create(a, b, operation)` builds the calculation object.
- **Command:** `CalculateCommand` runs the calculation and records it in history. `HistoryCommand` returns a copy of the history.

Trace of `add 5 3`:
1. `main()` in `cli.py` reads `add 5 3` and splits it into `["add", "5", "3"]`.
2. It checks that `add` is in the dictionary and that there are two numbers, then converts them with `float()`.
3. It selects the strategy `Operations.add` from the dictionary.
4. The factory `ArithmeticCalculation.create(5.0, 3.0, Operations.add)` builds the calculation.
5. `CalculateCommand(calculation, history, "add 5 3")` is created and `execute()` is called.
6. The command calls `calculation.execute()`, which calls `Operations.add(5.0, 3.0)` and gets `8.0`.
7. The command adds `add 5 3 = 8.0` to history and returns `8.0`, which the CLI prints.

## OOP

- **Encapsulation:** each calculation keeps its own `a`, `b`, and `operation` together with the `execute()` method that uses them. `HistoryCommand.execute()` returns a copy of the history list, so code that changes the returned list can't change the real history.
- **Abstraction:** `Calculation` is an abstract class with the abstract method `execute()`. It is a promise that every calculation can be executed. `Calculation` itself can't be created.
- **Inheritance:** `ArithmeticCalculation` inherits `__init__` and the `create()` factory from `Calculation`, so it only has to write its own `execute()`.
- **Polymorphism:** `CalculateCommand` just calls `self.calculation.execute()`. It works with any `Calculation` subclass that follows the `execute()` contract without knowing which one it has.
- **Composition:** a `CalculateCommand` holds a calculation and the history list, and a calculation holds an operation function. The objects are built from smaller pieces instead of inheriting everything.

## SOLID

- **Single responsibility:** `Operations` does arithmetic, calculations hold their values and run their operation, commands run actions and record history, and `cli.py` handles input and printing.
- **Open/closed:** subtraction, multiplication, and division were added after addition without changing `ArithmeticCalculation.execute()` or `CalculateCommand.execute()`. To add another operation, like power, I would add a static method to `Operations`, add one line to the `operations` dictionary in `cli.py`, and write tests. The execution code stays the same because it calls whatever operation it was given.
- **Liskov substitution:** any replacement `Calculation` subclass has to keep the same promise. `execute()` returns a number or raises a sensible error like `ValueError`, so `CalculateCommand` still works with it.
- **Interface segregation:** a calculation only has to provide one method, `execute()`. It isn't forced to have methods it doesn't need.
- **Dependency inversion:** `CalculateCommand` takes a `Calculation` (the abstraction) instead of creating a specific one, and a calculation is given its operation instead of hard-coding addition.

## Tests and GitHub Actions

Successful Actions run: https://github.com/joycerhee/is218-calculator-patterns/actions/runs/49623755211

The run passed 28 tests with 100% line coverage of the `calculator` package. The tests cover all four operations (including decimals, negatives, and zero), division by zero, the factory, the abstract class, calculations with different operations, both commands (including no entry after a failure, empty history, and the returned copy), and the CLI (success, unknown command, wrong operand counts, invalid numbers, division by zero, continuing after an error, history, blank lines, exit, and EOF).

## Coverage exclusions

- `Calculation.execute()` in `calculation.py` has `# pragma: no cover`. It is the abstract placeholder that only declares the contract. It has no real code, and it can never run because the abstract class can't be created.
- The `if __name__ == "__main__":` block in `__main__.py` has `# pragma: no cover`. It only calls `main()`, and `main()` is fully tested directly. The import line in `__main__.py` is still covered by a test.