import pytest
from calculator.operations import Operations


def test_subtract():
    # Normal numbers
    assert Operations.subtract(10, 4) == 6
    # Decimals
    assert Operations.subtract(5.5, 2.2) == pytest.approx(3.3)
    # Negative numbers
    assert Operations.subtract(-5, -3) == -2
    assert Operations.subtract(-5, 3) == -8
    # Zero
    assert Operations.subtract(0, 7) == -7
    assert Operations.subtract(7, 0) == 7


def test_multiply():
    # Normal numbers
    assert Operations.multiply(4, 3) == 12
    # Decimals
    assert Operations.multiply(2.5, 0.4) == pytest.approx(1.0)
    # Negative numbers
    assert Operations.multiply(-4, 3) == -12
    assert Operations.multiply(-4, -3) == 12
    # Zero
    assert Operations.multiply(0, 9) == 0
    assert Operations.multiply(9, 0) == 0


def test_divide():
    # Normal numbers
    assert Operations.divide(10, 2) == 5
    # Decimals
    assert Operations.divide(7.5, 2.5) == pytest.approx(3.0)
    # Negative numbers
    assert Operations.divide(-10, 2) == -5
    assert Operations.divide(-10, -2) == 5
    # Zero in the first slot (numerator)
    assert Operations.divide(0, 5) == 0


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        Operations.divide(5, 0)