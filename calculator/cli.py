from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations


def main() -> None:
    history: list[str] = []

    # Strategy mapping: map command names directly to static operation methods.
    operations = {
        "add": Operations.add,
        "subtract": Operations.subtract,
        "multiply": Operations.multiply,
        "divide": Operations.divide,
    }

    while True:
        try:
            words = input("> ").split()
        except EOFError:
            # Exit cleanly when input stream hits EOF (e.g., Ctrl+D).
            break

        # Handle blank input, exit, and history commands.
        if not words:
            continue

        command_name = words[0]

        if command_name == "exit":
            print("Goodbye")
            break

        if command_name == "history":
            entries = HistoryCommand(history).execute()
            if not entries:
                print("No history yet")
            else:
                for entry in entries:
                    print(entry)
            continue

        # Check the operation and operand count.
        if command_name not in operations:
            print(f"Unknown command: {command_name}. Try add, subtract, multiply, divide, history, or exit.")
            continue

        if len(words) != 3:
            print(f"Usage: {command_name} 5 3")
            continue

        # Convert operands to floats; reject non-numeric inputs with ValueError.
        try:
            a = float(words[1])
            b = float(words[2])
        except ValueError:
            print("Invalid number")
            continue

        # Path for "add 5 3": read input -> choose Operations.add -> create a calculation -> create and execute a command -> print the answer.
        operation = operations[command_name]
        calculation = ArithmeticCalculation.create(a, b, operation)
        command = CalculateCommand(calculation, history, " ".join(words))

        # Execute the command and display the result or error message.
        try:
            result = command.execute()
            print(result)
        except ValueError as error:
            print(error)