import pytest

from financial_calc.calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)


def test_simple_interest_correct():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(2000, 3.5, 4) == 280.0


def test_simple_interest_zero():
    assert calculate_simple_interest(0, 5, 2) == 0.0
    assert calculate_simple_interest(1000, 0, 2) == 0.0
    assert calculate_simple_interest(1000, 5, 0) == 0.0


def test_simple_interest_negative_raises():
    with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
        calculate_simple_interest(-100, 5, 2)
    with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
        calculate_simple_interest(100, -5, 2)
    with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
        calculate_simple_interest(100, 5, -2)


def test_compound_interest_correct():
   
    assert abs(calculate_compound_interest(1000, 5, 2, 1) - 1102.5) < 1e-6
    
    result = calculate_compound_interest(1000, 8, 1, 4)
    expected = 1000 * (1 + 8 / (100 * 4)) ** (4 * 1)
    assert abs(result - expected) < 1e-6


def test_compound_interest_zero():
    assert calculate_compound_interest(0, 5, 2) == 0.0
    assert calculate_compound_interest(1000, 0, 2) == 1000.0
    assert calculate_compound_interest(1000, 5, 0) == 1000.0


def test_compound_interest_negative_raises():
    with pytest.raises(ValueError, match="Аргументы principal, rate и time должны быть неотрицательными"):
        calculate_compound_interest(-1000, 5, 2)
    with pytest.raises(ValueError, match="Аргументы principal, rate и time должны быть неотрицательными"):
        calculate_compound_interest(1000, -5, 2)
    with pytest.raises(ValueError, match="Аргументы principal, rate и time должны быть неотрицательными"):
        calculate_compound_interest(1000, 5, -2)


def test_compound_interest_invalid_n():
    with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
        calculate_compound_interest(1000, 5, 2, 0)
    with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
        calculate_compound_interest(1000, 5, 2, -1)
    with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
        calculate_compound_interest(1000, 5, 2, 1.5)
    with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
        calculate_compound_interest(1000, 5, 2, "2")


def test_calculate_tax_correct():
    assert calculate_tax(1000, 13) == 130.0
    assert calculate_tax(2500, 20) == 500.0


def test_calculate_tax_zero():
    assert calculate_tax(0, 13) == 0.0
    assert calculate_tax(1000, 0) == 0.0


def test_calculate_tax_invalid_rate():
    with pytest.raises(ValueError, match="Налоговая ставка должна быть от 0 до 100"):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError, match="Налоговая ставка должна быть от 0 до 100"):
        calculate_tax(1000, 105)
    with pytest.raises(ValueError, match="Сумма не может быть отрицательной"):
        calculate_tax(-1000, 13)