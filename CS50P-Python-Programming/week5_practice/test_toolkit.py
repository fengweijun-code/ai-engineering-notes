import pytest
from toolkit import format_greeting, calculate_discount, get_grade, is_valid_username

def test_format_greeting():
    assert format_greeting() == "Hello, world!"
    assert format_greeting("    Nick    ") == "Hello, Nick!"
    assert format_greeting("       ") == "Hello, world!"

def test_calculate_discount():
    with pytest.raises(ValueError):
        calculate_discount(-1, 10)
    with pytest.raises(ValueError):
        calculate_discount(5, -20)
    with pytest.raises(ValueError):
        calculate_discount(5, 120)
    assert calculate_discount(5, 20) == 4

def test_get_grade():
    with pytest.raises(TypeError):
        get_grade("60")
    with pytest.raises(ValueError):
        get_grade(-1)
    with pytest.raises(ValueError):
        get_grade(101)
    assert get_grade(90) == "A"
    assert get_grade(80) == "B"
    assert get_grade(70) == "C"
    assert get_grade(60) == "D"
    assert get_grade(59) == "F"
    assert get_grade(0) == "F"

def test_is_valid_username():
    assert is_valid_username("ab") is False
    assert is_valid_username("abcdefghijklmnopq") is False
    assert is_valid_username("1ab") is False
    assert is_valid_username("_ab") is False
    assert is_valid_username("a1b!") is False
    assert is_valid_username(1234) is False
    assert is_valid_username("abc") is True
    assert is_valid_username("abcdefghijklmnop") is True
    assert is_valid_username("ab1_") is True

