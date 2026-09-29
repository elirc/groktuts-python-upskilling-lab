"""
Habit & Finance Tracker - Python Capstone Project
Run: python -m projects.habit_finance_tracker.tracker --help
"""

import json
from pathlib import Path
from datetime import date
from dataclasses import dataclass, asdict
from typing import List

DATA_FILE = Path(__file__).parent / "data.json"

@dataclass
class Habit:
    name: str
    streak: int = 0

@dataclass
class Transaction:
    date: str
    amount: float
    category: str
    type: str  # "income" or "expense"

class Tracker:
    def __init__(self):
        self.habits: List[Habit] = []
        self.transactions: List[Transaction] = []
        self._load()

    def _load(self):
        if DATA_FILE.exists():
            data = json.loads(DATA_FILE.read_text())
            self.habits = [Habit(**h) for h in data.get("habits", [])]
            self.transactions = [Transaction(**t) for t in data.get("transactions", [])]

    def save(self):
        data = {
            "habits": [asdict(h) for h in self.habits],
            "transactions": [asdict(t) for t in self.transactions],
        }
        DATA_FILE.write_text(json.dumps(data, indent=2))

    def add_habit(self, name: str):
        if any(h.name.lower() == name.lower() for h in self.habits):
            print("Habit already exists")
            return
        self.habits.append(Habit(name))
        self.save()
        print(f"Added habit: {name}")

    def log_transaction(self, amount: float, category: str, type_: str):
        tx = Transaction(date=date.today().isoformat(), amount=amount, category=category, type=type_)
        self.transactions.append(tx)
        self.save()
        print(f"Logged {type_}: ${amount:.2f} - {category}")

    def report(self):
        print("\n=== HABITS ===")
        for h in self.habits:
            print(f"- {h.name}: {h.streak} day streak")

        total_expense = sum(t.amount for t in self.transactions if t.type == "expense")
        total_income = sum(t.amount for t in self.transactions if t.type == "income")
        print(f"\n=== FINANCE ===")
        print(f"Income: ${total_income:.2f}")
        print(f"Expenses: ${total_expense:.2f}")
        print(f"Net: ${(total_income - total_expense):.2f}")

def main():
    import argparse
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser("add-habit")
    p.add_argument("name")

    p = sub.add_parser("log")
    p.add_argument("amount", type=float)
    p.add_argument("category")
    p.add_argument("--type", choices=["income", "expense"], default="expense")

    sub.add_parser("report")

    args = parser.parse_args()
    t = Tracker()

    if args.cmd == "add-habit":
        t.add_habit(args.name)
    elif args.cmd == "log":
        t.log_transaction(args.amount, args.category, args.type)
    elif args.cmd == "report":
        t.report()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
