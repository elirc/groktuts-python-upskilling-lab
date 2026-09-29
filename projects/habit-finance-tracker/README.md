# Habit & Finance Tracker (Python Capstone)

## Features
- Add habits
- Log income/expenses
- Generate reports
- JSON persistence

## Run
```bash
cd projects/habit-finance-tracker
python tracker.py add-habit "Read 20 pages"
python tracker.py log 42.75 Groceries --type expense
python tracker.py report
```

## Tests
```bash
pytest projects/habit-finance-tracker/tests/
```
