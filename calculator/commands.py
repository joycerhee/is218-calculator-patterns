from calculator.calculation import Calculation


class CalculateCommand:
    # Command that executes a calculation and records a formatted entry in history.

    def __init__(self, calculation: Calculation, history: list[str], label: str) -> None:
        # Store the calculation object, shared history list, and display label.
        self.calculation = calculation
        self.history = history
        self.label = label

    def execute(self) -> float:
        # Compute the result before mutating history so failures leave history untouched.
        result = self.calculation.execute()
        self.history.append(f"{self.label} = {result}")
        return result


class HistoryCommand:
    # Command that returns a shallow copy of the calculation history list.

    def __init__(self, history: list[str]) -> None:
        # Store a reference to the history list.
        self.history = history

    def execute(self) -> list[str]:
        # Return a copy so callers modifying the returned list cannot mutate internal history.
        return self.history.copy()