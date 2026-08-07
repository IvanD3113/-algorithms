"""Utilities for calculating Fibonacci numbers and sequences."""

from typing import List


def _validate_input(n: int) -> None:
    """Validate that `n` is a non-negative integer.

    Args:
        n: The value to validate.

    Raises:
        TypeError: If `n` is not an integer.
        ValueError: If `n` is negative.
    """
    if not isinstance(n, int):
        raise TypeError("n must be an int")
    if n < 0:
        raise ValueError("n must be >= 0")


def nth_fibonacci(n: int) -> int:
    """Return the Fibonacci number at position `n`.

    Args:
        n: The zero-based position in the Fibonacci sequence.

    Returns:
        The Fibonacci number at position `n`.

    Raises:
        TypeError: If `n` is not an integer.
        ValueError: If `n` is negative.
    """
    _validate_input(n)

    a, b = 0, 1

    if n <= 1:
        return n

    for _ in range(2, n + 1):
        a, b = b, a + b

    return b


def fibonacci_sequence(n: int) -> List[int]:
    """Return the first `n` Fibonacci numbers.

    Args:
        n: The number of Fibonacci values to return.

    Returns:
        A list containing the Fibonacci values from 0 through {n-1}.

    Raises:
        TypeError: If `n` is not an integer.
        ValueError: If `n` is negative.
    """
    _validate_input(n)

    fib_list = []

    for i in range(n):
        fib_list.append(nth_fibonacci(i))

    return fib_list
