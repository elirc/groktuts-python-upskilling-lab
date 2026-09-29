import pytest
from projects.habit_finance_tracker.tracker import Tracker, Habit, Transaction

def test_add_habit(tmp_path, monkeypatch):
    monkeypatch.setattr("projects.habit_finance_tracker.tracker.DATA_FILE", tmp_path / "data.json")
    t = Tracker()
    t.add_habit("Morning Run")
    assert len(t.habits) == 1
    assert t.habits[0].name == "Morning Run"

def test_log_and_report(capsys, tmp_path, monkeypatch):
    monkeypatch.setattr("projects.habit_finance_tracker.tracker.DATA_FILE", tmp_path / "data.json")
    t = Tracker()
    t.log_transaction(1200, "Salary", "income")
    t.log_transaction(45.5, "Groceries", "expense")

    t.report()
    captured = capsys.readouterr()
    assert "Income: $1200.00" in captured.out
    assert "Expenses: $45.50" in captured.out
