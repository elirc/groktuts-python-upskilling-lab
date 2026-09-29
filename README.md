# python-upskilling-lab

A structured, hands-on curriculum to take you from beginner to junior/mid-level in **Python**.

This is the Python companion to the web-dev-upskilling-lab. Same philosophy: real-world examples, lessons with runnable code, line-by-line explanations, common mistakes, experiments, mini challenges, automated practice drills with starter/solution/tests, and capstone projects.

## Who This Is For
- Beginners who know basic programming and want to become productive in Python.
- Developers coming from other languages (JS, Java, C#) wanting deep Python mastery.
- Junior developers who want to strengthen fundamentals + modern Python (3.10+).
- People preparing for backend, data, automation, or scripting roles.

## Recommended Study Order
1. Go through lessons in order.
2. Run every example.
3. Do the "Try changing this" and mini challenges.
4. Complete the matching practice drills until all tests pass.
5. Build the final project at the end of major sections.
6. Revisit weak areas after building projects.

## Repository Structure
```
python-upskilling-lab/
├── README.md
├── requirements.txt
├── pytest.ini
├── python/                  # 18 lessons
│   ├── 01-lesson/
│   └── ...
├── practice/
│   └── python/
│       ├── basics/
│       ├── data-structures/
│       ├── functions-oop/
│       ├── async/
│       ├── web/
│       └── testing/
│       (each has: starter.py, solution.py, test_*.py, expected-output.md, README.md)
├── projects/
│   └── habit-finance-tracker/   # Final capstone
```

## How to Run

```bash
# Setup
cd python-upskilling-lab
python -m venv .venv
.venv\Scripts\activate     # Windows
# or source .venv/bin/activate on Mac/Linux

pip install -r requirements.txt

# Run all practice tests
pytest

# Run specific practice area
pytest practice/python/data-structures/

# Run a lesson example
python python/01-lesson/example.py
```

## Lessons Overview (18 lessons)

**Core Python**
- 01 Variables, types & values
- 02 Strings & text processing
- 03 Numbers, math & dates
- 04 Lists, tuples & sequences
- 05 Dicts, sets & collections
- 06 Control flow & comprehensions
- 07 Functions, *args, **kwargs, scope
- 08 Advanced functions (closures, decorators intro)
- 09 Classes, inheritance, dataclasses
- 10 Magic methods & protocols
- 11 Modules, packages, imports
- 12 Error handling & context managers
- 13 Iterators, generators & yield
- 14 Decorators & contextlib
- 15 Asyncio basics
- 16 Files, JSON, CSV & pathlib
- 17 Testing with pytest + fixtures
- 18 Capstone project lessons

## Practice System
Each practice folder contains 6–10 drills:
- `starter.py` — implement here
- `solution.py` — reference (study after attempting)
- `test_*.py` — pytest tests (pass on solutions)
- `expected-output.md`
- README with goals

Run `pytest` — solutions pass, starters will fail with clear messages until implemented.

## Final Project: Habit & Finance Tracker
A real CLI + persistence project that combines:
- Domain models (Habits, Transactions)
- File-based storage (JSON)
- Rich reporting + filtering
- Async simulation for "API sync"
- Full test coverage
- CLI interface with argparse or Typer

## Suggested 6-Week Plan

**Weeks 1-2**: Lessons 01-10 + practice/python/basics + data-structures + functions-oop

**Week 3**: Lessons 11-14 + error handling, generators, decorators

**Week 4**: Lessons 15-17 + async + testing

**Week 5-6**: Build the final project in `projects/habit-finance-tracker`

## What "Junior Ready" Means Here
You can:
- Write clean, idiomatic Python
- Use comprehensions, generators, decorators effectively
- Build and test classes + small CLIs
- Handle files, JSON, errors robustly
- Write pytest tests with fixtures
- Understand basic async

## What Starts to Mean Mid-Level
- Design clean domain models
- Write maintainable async code
- Use advanced collections, typing, protocols
- Refactor for performance/readability
- Build small web services or data pipelines

## Examples Used
Realistic domains: habit tracking, personal finance, workout logs, recipe catalogs, support ticket systems, travel planning.

No toy "hello world" or generic todo lists.

---

Start with `python/01-lesson/`. Build real skill through deliberate practice.
