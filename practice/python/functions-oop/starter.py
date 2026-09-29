from dataclasses import dataclass
from typing import Optional

@dataclass
class Habit:
    name: str
    streak: int = 0

def create_habit(name: str) -> Habit:
    return Habit(name)  # TODO improve

class HabitTracker:
    def __init__(self):
        self.habits: list[Habit] = []

    def add(self, habit: Habit):
        pass

    def longest_streak(self) -> Optional[Habit]:
        return None

    def filter_by_min_streak(self, min_streak: int) -> list[Habit]:
        return []
