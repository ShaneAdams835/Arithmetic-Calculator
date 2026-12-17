
# Unit Test File

import pytest
import calculator

# Test addition
@pytest.mark.parametrize("num1, num2, expected", [
    (5, 3, 8),
    (-5, 32, 27),
    (50, -32, 18),
    (-5, -23, -28),
    (10.5, 3, 13.5),
    (10, 3.90, 13.90),
    (10.5, 3.5, 14.0)
])
def test_add(num1, num2, expected):
    assert calculator.add(num1, num2) == pytest.approx(expected)

# Test subtraction
@pytest.mark.parametrize("num1, num2, expected", [
    (10, 5, 5),
    (-10, 5, -15),
    (10, -5, 15),
    (-10, -5, -5),
    (10.5, 5, 5.5),
    (-10.5, 5, -15.5),
    (10.5, -5.5, 16.0),
    (-10.5, -5.5, -5.0)
])
def test_subtract(num1, num2, expected):
    assert calculator.subtract(num1, num2) == pytest.approx(expected)

# Test multiplication
@pytest.mark.parametrize("num1, num2, expected", [
    (4, 5, 20),
    (-4, 5, -20),
    (4, -5, -20),
    (-4, -5, 20),
    (0, 5, 0),
    (4, 0, 0),
    (1.5, 2, 3),
    (4, 5.5, 22.0),
    (-1.5, 2, -3),
    (4, -1.5, -6.0),
    (-1.5, -1.5, 2.25)
])
def test_product(num1, num2, expected):
    assert calculator.product(num1, num2) == pytest.approx(expected)

# Test division
@pytest.mark.parametrize("num1, num2, expected", [
    (10, 2, 5),
    (-10, 2, -5),
    (10, -2, -5),
    (-10, -2, 5),
    (0, 2, 0),
    (1.5, 2, 0.75),
    (-1.5, 2, -0.75),
    (1, 2.5, 0.4),
    (1, -2.5, -0.4),
    (-1.5, -2.5, 0.6)
])
def test_divide(num1, num2, expected):
    assert calculator.divide(num1, num2) == pytest.approx(expected)

def test_divide_by_zero():
    assert calculator.divide(10, 0) == "MATH ERROR!"

# Test power
@pytest.mark.parametrize("num1, exponent, expected", [
    (2, 3, 8),
    (2, -2, 0.25),
    (-2, 2, 4),
    (-2, 3, -8),
    (2.2, 3, 10.648),
    (-2.2, 3, -10.648),
    (2, 3.3, 9.849155306759329),
    (2, 0, 1),
    (2, 1, 2),
    (0, 1, 0)
])

def test_power(num1, exponent, expected):
    assert calculator.power(num1, exponent) == pytest.approx(expected)


def test_power_zero_with_negative_exponent():
    with pytest.raises(ZeroDivisionError):
        calculator.power(0, -2)
