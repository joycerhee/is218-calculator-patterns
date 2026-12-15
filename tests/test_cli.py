from calculator.cli import main


def _run_cli(monkeypatch, capsys, inputs: list[str]) -> list[str]:
    answers = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main()
    return capsys.readouterr().out.splitlines()


def test_cli_operations_success(monkeypatch, capsys):
    lines = _run_cli(
        monkeypatch,
        capsys,
        [
            "add 5 3",
            "subtract 10 4",
            "multiply 3 2.5",
            "divide 6 3",
            "subtract -5 3",
            "exit",
        ],
    )
    assert "8.0" in lines
    assert "6.0" in lines
    assert "7.5" in lines
    assert "2.0" in lines
    assert "-8.0" in lines


def test_cli_unknown_command(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["hello", "exit"])
    assert "Unknown command: hello. Try add, subtract, multiply, divide, history, or exit." in lines


def test_cli_wrong_operand_count(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["add 5", "add 5 3 4", "exit"])
    assert lines.count("Usage: add 5 3") == 2


def test_cli_invalid_number(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["add x 3", "exit"])
    assert "Invalid number" in lines


def test_cli_divide_by_zero_leaves_history_empty(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["divide 1 0", "history", "exit"])
    assert "Cannot divide by zero" in lines
    assert "No history yet" in lines


def test_cli_continues_after_error(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["add x 3", "add 2 4", "exit"])
    assert "Invalid number" in lines
    assert "6.0" in lines


def test_cli_history_empty_and_ordered(monkeypatch, capsys):
    lines = _run_cli(
        monkeypatch,
        capsys,
        [
            "history",
            "add 1 2",
            "multiply 2 3",
            "history",
            "exit",
        ],
    )
    assert "No history yet" in lines
    assert lines.index("add 1 2 = 3.0") < lines.index("multiply 2 3 = 6.0")


def test_cli_blank_line(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["", "exit"])
    assert "Goodbye" in lines


def test_cli_exit_prints_goodbye(monkeypatch, capsys):
    lines = _run_cli(monkeypatch, capsys, ["exit"])
    assert "Goodbye" in lines


def test_cli_eof(monkeypatch, capsys):
    def end_of_input(prompt=""):
        raise EOFError

    monkeypatch.setattr("builtins.input", end_of_input)
    main()
    lines = capsys.readouterr().out.splitlines()
    assert lines == []

def test_entry_point_imports_main():
    # Importing the entry module runs its import line; the guarded main() call is excluded.
    import calculator.__main__ as entry

    assert entry.main is main