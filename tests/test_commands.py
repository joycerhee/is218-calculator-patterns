import pytest
from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations


def test_calculate_command_returns_result_and_updates_history():
    history: list[str] = []
    calc = ArithmeticCalculation.create(6, 4, Operations.add)
    cmd = CalculateCommand(calc, history, "add 6 4")

    result = cmd.execute()

    assert result == 10
    assert history == ["add 6 4 = 10"]


def test_calculate_command_divide_by_zero_leaves_history_empty():
    history: list[str] = []
    calc = ArithmeticCalculation.create(8, 0, Operations.divide)
    cmd = CalculateCommand(calc, history, "divide 8 0")

    with pytest.raises(ValueError):
        cmd.execute()

    assert history == []


def test_history_command_empty_list():
    history: list[str] = []
    cmd = HistoryCommand(history)

    assert cmd.execute() == []


def test_history_command_returns_independent_copy():
    history = ["add 2 3 = 5"]
    cmd = HistoryCommand(history)

    returned = cmd.execute()
    returned.append("add 9 1 = 10")
    returned.clear()

    assert history == ["add 2 3 = 5"]