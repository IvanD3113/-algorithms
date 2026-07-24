"""
Function for the sum of the decimal digits of a non-negative integer.

Examples:
    sum_of_digits(1111) ->4
    sum_of_digits(2572) ->16

Notes:
- Works only with non-negative integers.
- Time: O(d) where d is number of digits. Space: O(1).
"""

def sum_digits(number: int) -> int:
    """
    Computes the sum of digits of a number.

    :param number: Non-negative integer.
    :return: Sum of digits.
    """
    if not isinstance(number, int):
        raise TypeError("The input must be an integer!")
    
    if number < 0:
        raise ValueError("The number must be >=0!")
    
    result = 0
    while number:
        result += number%10
        number //= 10

    return result
