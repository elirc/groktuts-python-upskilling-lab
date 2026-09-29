from collections import Counter
tx = [{"cat": "food"}, {"cat": "food"}, {"cat": "transport"}]
print(Counter(t["cat"] for t in tx))
