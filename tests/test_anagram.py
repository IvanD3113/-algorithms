import pytest

from src.anagram import is_anagram


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("earth", "heart"),
        ("the eyes", "they see"),
        ("School master", "The classroom"),
        ("456789", "987654"),
        ("a!b?", "?ba!"),
    ],
)
def test_true(a: str, b: str) -> None:
    assert is_anagram(a, b)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("world", "words"),
        ("aabb", "abbb"),
        ("xyz", "xy"),
        ("cat", "cats"),
        ("python", "typhonx"),
    ],
)
def test_false(a: str, b: str) -> None:
    assert not is_anagram(a, b)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("1 2", "21"),     
        ("the eyes", "they see"),
    ],
)
def test_ignores_spaces(a: str, b: str) -> None:
    assert is_anagram(a, b)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("", ""),
        (" ", ""),
    ],
)
def test_empty(a: str, b: str) -> None:
    assert is_anagram(a, b)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("earth", "heart"),
        ("the eyes", "they see"),
    ],
)
def test_symmetry(a: str, b: str) -> None:
    assert is_anagram(a, b) == is_anagram(b, a)
