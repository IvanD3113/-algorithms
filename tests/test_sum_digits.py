import pytest

from src.sum_digits import sum_digits

def test_sum_digits_same_digit():
    expected_result = 4
    actual_result = sum_digits(1111)
    assert expected_result == actual_result

def test_sum_digits_zero():
    expected_result = 0
    actual_result = sum_digits(0)
    assert expected_result == actual_result

def test_sum_digits_sting():
    with pytest.raises(TypeError):
        sum_digits("True")

def test_sum_digits_real():
    with pytest.raises(TypeError):
        sum_digits(1.0)

def test_sum_digits_negative():
    with pytest.raises(ValueError):
        sum_digits(-1)