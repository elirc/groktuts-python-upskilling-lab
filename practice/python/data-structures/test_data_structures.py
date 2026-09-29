import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import importlib.util
spec = importlib.util.spec_from_file_location('solution', Path(__file__).parent / 'solution.py')
solution = importlib.util.module_from_spec(spec)
spec.loader.exec_module(solution)
group_transactions_by_category = solution.group_transactions_by_category
top_n_expenses = solution.top_n_expenses
find_duplicate_habits = solution.find_duplicate_habits
flatten_daily_logs = solution.flatten_daily_logs
invert_lookup = solution.invert_lookup
    group_transactions_by_category, top_n_expenses, 
    find_duplicate_habits, flatten_daily_logs, invert_lookup
)

def test_group():
    data = [{"category": "food", "amount": 10}, {"category": "food", "amount": 5}]
    res = group_transactions_by_category(data)
    assert "food" in res and len(res["food"]) == 2

def test_top_n():
    tx = [{"amount": 100, "type": "expense"}, {"amount": 50, "type": "expense"}]
    assert top_n_expenses(tx, 1)[0]["amount"] == 100

def test_duplicates():
    assert find_duplicate_habits(["run", "gym", "run"]) == ["run"]

def test_flatten():
    assert flatten_daily_logs([["a"], ["b", "c"]]) == ["a", "b", "c"]

def test_invert():
    res = invert_lookup({"a": "x", "b": "x"})
    assert "x" in res and len(res["x"]) == 2

def test_expanded_ds():
    assert solution.group_by_status([{"status":"open"}, {"status":"open"}])["open"]
    assert solution.top_k_frequent(["a","a","b"], 1)[0] == "a"
    assert solution.sliding_window_max([1,3,2,4], 2) == [3,3,4]
