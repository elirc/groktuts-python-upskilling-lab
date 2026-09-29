# 01 - Variables, Types, and Values

## Learning Goal
Master Python's dynamic typing, basic data types, mutability vs immutability, and how variables actually work (names pointing to objects).

## Real-World Use Case
A habit tracker stores user profile info, current streak counts, and whether a habit is active. Understanding types and mutability prevents nasty bugs.

## Concepts Covered
- Variables are names, not boxes
- Common types: int, float, str, bool, None
- `type()`, `isinstance()`
- Mutability (list/dict vs int/str/tuple)
- `id()` and object identity
- `None` and the `is` operator

## Runnable Example

```python
# python/01-lesson/example.py
name = "Alex Rivera"
streak = 14
is_active = True
goal = None

print(type(streak))           # <class 'int'>
print(isinstance(is_active, bool))

# Mutation matters
tags = ["fitness", "health"]
tags2 = tags
tags.append("morning")
print(tags2)                  # ['fitness', 'health', 'morning'] — same object!

# Immutable
score = 87
score = score + 5             # new int object
print(score)

# Identity
print(goal is None)           # True — preferred over ==
```

## Line-by-Line Explanation
- Assignment `name = "..."` binds the name `name` to a string object.
- Lists are mutable — changes affect all references.
- `None` is a singleton. Always use `is None` / `is not None`.

## Common Mistakes
- Using `==` to check for `None`.
- Assuming all variables behave like primitives from other languages.
- Accidentally sharing mutable defaults in functions (later lesson).

## Try Changing This
- Create a list of habits and assign it to two variables. Mutate one.
- Use `id()` on an int before and after adding 1.

## Mini Challenge
Create variables for a finance entry: `amount = 42.50`, `category`, `date` (as string), `is_recurring`. Then create a mutable list of tags and demonstrate that reassigning one variable doesn't affect the other.
