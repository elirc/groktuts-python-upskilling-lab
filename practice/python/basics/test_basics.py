import pytest
from datetime import date, timedelta
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from solution import (
    is_valid_habit_name, calculate_streak, normalize_amount,
    merge_tags, safe_divide
)

def test_is_valid_habit_name():
    assert is_valid_habit_name("run") is True
    assert is_valid_habit_name("  ab  ") is False
    assert is_valid_habit_name("") is False

def test_normalize_amount():
    assert normalize_amount(" $ 42.50 ") == 42.50
    assert normalize_amount("1,234.99") == 1234.99

def test_merge_tags():
    assert merge_tags(["a", "b"], ["b", "c"]) == ["a", "b", "c"]

def test_safe_divide():
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0) is None

def test_calculate_streak():
    today = date.today().isoformat()
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    assert calculate_streak([yesterday, today]) == 2
    assert calculate_streak([]) == 0

def test_expanded_python_basics():
    assert is_strong_password("Abc12345") is True
    assert parse_amounts("Paid $12.50 and 30.00") == [12.5, 30.0]
    assert normalize_category("Food & Drink") == "food-&-drink"
    assert validate_transaction({"amount": 10, "category": "food"}) == []
    assert categorize_expense(5) == "small"
    assert len(rolling_average([1,2,3,4], 2)) == 4
