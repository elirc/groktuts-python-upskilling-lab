# 01 - Variables, Types, and Values
name = "Alex Rivera"
streak = 14
is_active = True
goal = None

print("Type of streak:", type(streak))
print("Is active bool?", isinstance(is_active, bool))

tags = ["fitness", "health"]
tags2 = tags
tags.append("morning")
print("Shared list after append:", tags2)

score = 87
score = score + 5
print("New score:", score)

print("goal is None?", goal is None)
