import pytest

from lab06.calculator import Calculator


@pytest.mark.parametrize(("a", "b", "expected"), [
    (2, 3, 5), (-5, 2, -3), (0, 0, 0), (0.5, 0.25, 0.75),
])
def test_add(a, b, expected):
    assert Calculator.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(("a", "b", "expected"), [
    (12, 4, 3), (-9, 2, -4.5), (0, 5, 0), (1, 3, 1 / 3),
])
def test_divide(a, b, expected):
    assert Calculator.divide(a, b) == pytest.approx(expected)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError, match="Делить на ноль нельзя"):
        Calculator.divide(5, 0)


@pytest.mark.parametrize(("number", "expected"), [
    (-7, False), (0, False), (1, False), (2, True), (3, True),
    (4, False), (9, False), (29, True), (49, False),
])
def test_is_prime(number, expected):
    assert Calculator.is_prime_number(number) is expected
