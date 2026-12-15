import pytest
from calculator.calculation import ArithmeticCalculation
from calculator.operations import Operations


def test_calculation_operations():
    sub_calc = ArithmeticCalculation.create(10, 4, Operations.subtract)
    mul_calc = ArithmeticCalculation.create(6, 3, Operations.multiply)
    div_calc = ArithmeticCalculation.create(12, 4, Operations.divide)

    assert sub_calc.execute() == 6
    assert mul_calc.execute() == 18
    assert div_calc.execute() == 3


def test_calculation_divide_by_zero():
    div_zero_calc = ArithmeticCalculation.create(5, 0, Operations.divide)

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        div_zero_calc.execute()