"""
Anagram checking algorithms.
- Spaces are ignored.
- Comparison is case-insensitive.
- All other characters are compared literally (punctuation/numbers are kept).

Complexity:
- is_anagram  : O(n log n) time (sorting), O(n) space.
"""

def _normalize(value: str) -> str:
    """Normalize a string for anagram comparison.

    The normalization converts all letters to lowercase and removes spaces.
    Punctuation, numbers, and other characters remain unchanged.

    Args:
        value: The string to normalize.

    Returns:
        The lowercase string with all spaces removed.
    """
    return value.replace(" ", "").lower()


def is_anagram(word_one: str, word_two: str) -> bool:
    """
    Checks whether two words are anagrams using sorting.

    Args:
        word_one: First word.
        word_two: Second word.

    Returns:
        True if the inputs are anagrams, otherwise False.
    """
    a = _normalize(word_one)
    b = _normalize(word_two)
    if len(a) != len(b):
        return False
    return sorted(a) == sorted(b)
