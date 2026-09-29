from datetime import date, datetime

def is_valid_habit_name(name: str) -> bool:
    return bool(name and len(name.strip()) >= 3)

def calculate_streak(dates: list[str]) -> int:
    if not dates:
        return 0
    sorted_dates = sorted(datetime.fromisoformat(d).date() for d in dates)
    today = date.today()
    streak = 0
    current = today
    for d in reversed(sorted_dates):
        if d == current:
            streak += 1
            current = current.fromordinal(current.toordinal() - 1)
        elif d < current:
            break
    return streak

def normalize_amount(raw: str) -> float:
    cleaned = raw.replace("$", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0

def merge_tags(*tag_lists) -> list[str]:
    seen = set()
    result = []
    for tags in tag_lists:
        for t in tags:
            if t not in seen:
                seen.add(t)
                result.append(t)
    return result

def safe_divide(a: float, b: float) -> float | None:
    return a / b if b != 0 else None

# ===== 10x EXPANDED PYTHON DRILLS =====

def is_strong_password(pw: str) -> bool:
    return len(pw) >= 8 and any(c.isdigit() for c in pw) and any(c.isupper() for c in pw)

def parse_amounts(text: str) -> list[float]:
    import re
    return [float(m) for m in re.findall(r'[\$]?(\d+\.?\d*)', text)]

def calculate_streak_dates(dates: list[str]) -> list[str]:
    # return consecutive streak dates
    from datetime import datetime, timedelta
    if not dates: return []
    ds = sorted(datetime.fromisoformat(d).date() for d in dates)
    streak = [ds[-1]]
    for i in range(len(ds)-2, -1, -1):
        if (streak[0] - ds[i]).days == 1:
            streak.insert(0, ds[i])
        else:
            break
    return [d.isoformat() for d in streak]

def normalize_category(cat: str) -> str:
    return cat.strip().lower().replace(" ", "-")

def validate_transaction(tx: dict) -> list[str]:
    errors = []
    if not tx.get("amount") or tx["amount"] <= 0: errors.append("amount")
    if not tx.get("category"): errors.append("category")
    return errors

def merge_preferences(defaults: dict, overrides: dict) -> dict:
    return {**defaults, **overrides}

def find_longest_streak(all_dates: list[str]) -> int:
    from datetime import datetime, timedelta
    ds = sorted(set(datetime.fromisoformat(d).date() for d in all_dates))
    if not ds: return 0
    max_streak = cur = 1
    for i in range(1, len(ds)):
        if (ds[i] - ds[i-1]).days == 1: cur += 1
        else: cur = 1
        max_streak = max(max_streak, cur)
    return max_streak

def safe_json_load(s: str, default=None):
    import json
    try: return json.loads(s)
    except: return default

def categorize_expense(amount: float) -> str:
    if amount < 10: return "small"
    if amount < 100: return "medium"
    return "large"

def rolling_average(nums: list[float], window: int) -> list[float]:
    if window <= 0: return []
    avgs = []
    for i in range(len(nums)):
        start = max(0, i - window + 1)
        avgs.append(sum(nums[start:i+1]) / (i - start + 1))
    return avgs
