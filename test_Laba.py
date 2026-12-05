import pytest
from algorithms import Algorithms


def test_find_min_positive_valid():
    assert Algorithms.find_min_positive([10, 3.5, 7, 22]) == 3.5

def test_find_min_positive_invalid():
    with pytest.raises(ValueError):
        Algorithms.find_min_positive([5, -2, 8])
    with pytest.raises(ValueError):
        Algorithms.find_min_positive([])


def test_sum_negative_valid():
    assert Algorithms.sum_negative([-1, -5, -4.5]) == -10.5

def test_sum_negative_invalid():
    with pytest.raises(ValueError):
        Algorithms.sum_negative([-3, 0, -2])
    with pytest.raises(ValueError):
        Algorithms.sum_negative([])


# 3. N-й элемент последовательности Фибоначчи
def test_fibonacci_valid():
    assert Algorithms.fibonacci(0) == 0
    assert Algorithms.fibonacci(1) == 1
    assert Algorithms.fibonacci(7) == 13

def test_fibonacci_invalid():
    with pytest.raises(ValueError):
        Algorithms.fibonacci(-3)
    with pytest.raises(ValueError):
        Algorithms.fibonacci(2.5)


def test_calculate_current_valid():
    assert Algorithms.calculate_current(12, 4) == 3.0

def test_calculate_current_invalid():
    with pytest.raises(ZeroDivisionError):
        Algorithms.calculate_current(12, 0)
    with pytest.raises(ValueError):
        Algorithms.calculate_current(12, -5)
    with pytest.raises(TypeError):
        Algorithms.calculate_current("12", 4)