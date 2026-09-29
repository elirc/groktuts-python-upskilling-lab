from dataclasses import dataclass
from typing import Optional

@dataclass
class Habit:
    name: str
    streak: int = 0

def create_habit(name: str) -> Habit:
    if not name or len(name.strip()) < 3:
        raise ValueError("Habit name too short")
    return Habit(name.strip())

class HabitTracker:
    def __init__(self):
        self.habits: list[Habit] = []

    def add(self, habit: Habit):
        self.habits.append(habit)

    def longest_streak(self) -> Optional[Habit]:
        if not self.habits:
            return None
        return max(self.habits, key=lambda h: h.streak)

    def filter_by_min_streak(self, min_streak: int) -> list[Habit]:
        return [h for h in self.habits if h.streak >= min_streak]
