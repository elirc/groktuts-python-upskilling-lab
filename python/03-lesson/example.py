logs = [45, 30, 60]
logs.append(25)
print(logs[1:3])
first, *rest = logs
print(first, rest)
