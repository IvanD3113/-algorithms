import pytest

from src import fibonacci

def test_negative_input():
    with pytest.raises(ValueError):
        fibonacci.fibonacci_sequence(-1)

def test_string_input():
    with pytest.raises(TypeError):
        fibonacci.fibonacci_sequence("0")

def test_float_input():
    with pytest.raises(TypeError):
        fibonacci.fibonacci_sequence(2.2)

def test_zero():
    expected_result = []
    actual_result = fibonacci.fibonacci_sequence(0)
    assert expected_result == actual_result

def test_ten():
    expected_result = [0,1,1,2,3,5,8,13,21,34]
    actual_result = fibonacci.fibonacci_sequence(10)
    assert expected_result == actual_result