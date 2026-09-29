import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from solution import Habit, create_habit, HabitTracker

def test_create_habit():
    h = create_habit("  run  ")
    assert h.name == "run"
    with pytest.raises(ValueError):
        create_habit("ab")

def test_tracker():
    tracker = HabitTracker()
    tracker.add(Habit("gym", 12))
    tracker.add(Habit("read", 45))
    assert tracker.longest_streak().name == "read"
    assert len(tracker.filter_by_min_streak(20)) == 1
