import pytest

from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


class TestAdd:
    def test_positive_numbers(self, calc):
        assert calc.add(2, 3) == 5

    def test_negative_numbers(self, calc):
        assert calc.add(-1, -1) == -2

    def test_zero(self, calc):
        assert calc.add(0, 5) == 5


class TestSubtract:
    def test_positive_numbers(self, calc):
        assert calc.subtract(10, 3) == 7

    def test_negative_result(self, calc):
        assert calc.subtract(3, 10) == -7

    def test_zero(self, calc):
        assert calc.subtract(5, 0) == 5


class TestMultiply:
    def test_positive_numbers(self, calc):
        assert calc.multiply(4, 3) == 12

    def test_by_zero(self, calc):
        assert calc.multiply(5, 0) == 0

    def test_negative_numbers(self, calc):
        assert calc.multiply(-2, 3) == -6


class TestDivide:
    def test_even_division(self, calc):
        assert calc.divide(10, 2) == 5

    def test_float_result(self, calc):
        assert calc.divide(7, 2) == 3.5

    def test_divide_by_zero(self, calc):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(10, 0)


class TestPower:
    def test_positive_exponent(self, calc):
        assert calc.power(2, 3) == 8

    def test_zero_exponent(self, calc):
        assert calc.power(5, 0) == 1

    def test_negative_exponent(self, calc):
        assert calc.power(2, -1) == 0.5
