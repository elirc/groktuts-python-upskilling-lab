# 02 - Strings and Text Processing

## Learning Goal
Become fluent with Python string methods, f-strings, slicing, and common text cleaning patterns.

## Real-World Use Case
Parsing transaction descriptions, cleaning user-entered habit names, generating reports.

## Runnable Example

```python
desc = "   coffee at Blue Bottle - $4.85   "
clean = desc.strip().lower()
print(clean)

amount_str = clean.split("$")[-1]
print(float(amount_str))

parts = "habit:run, duration:30min".split(", ")
print({k: v for k, v in (p.split(":") for p in parts)})

print(f"Streak: {14:02d} days")
print("User: {name}".format(name="Sam"))
```

## Mini Challenge
Take a messy string like `"  PAYMENT - Groceries 42.75 USD  "` and extract the amount as float and category cleanly using string methods.
