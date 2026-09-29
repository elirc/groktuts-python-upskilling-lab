from collections import defaultdict

def group_transactions_by_category(transactions):
    groups = defaultdict(list)
    for t in transactions:
        groups[t["category"]].append(t)
    return dict(groups)

def top_n_expenses(transactions, n=3):
    expenses = [t for t in transactions if t.get("type") == "expense"]
    return sorted(expenses, key=lambda x: -x["amount"])[:n]

def find_duplicate_habits(habits):
    seen = set()
    dups = set()
    for h in habits:
        if h in seen:
            dups.add(h)
        seen.add(h)
    return sorted(dups)

def flatten_daily_logs(logs):
    return [item for sublist in logs for item in sublist]

def invert_lookup(mapping):
    result = defaultdict(list)
    for k, v in mapping.items():
        result[v].append(k)
    return dict(result)

# ===== 10x more data structure drills =====

def group_by_status(items):
    from collections import defaultdict
    g = defaultdict(list)
    for i in items: g[i.get('status','unknown')].append(i)
    return dict(g)

def find_max_by_key(items, key):
    return max(items, key=lambda x: x.get(key, 0)) if items else None

def flatten_and_unique(lists):
    seen = set()
    out = []
    for lst in lists:
        for x in lst:
            if x not in seen:
                seen.add(x)
                out.append(x)
    return out

def build_adjacency_list(edges):
    from collections import defaultdict
    g = defaultdict(list)
    for a,b in edges: g[a].append(b)
    return dict(g)

def top_k_frequent(items, k):
    from collections import Counter
    return [x for x, _ in Counter(items).most_common(k)]

def merge_sorted_lists(lists):
    return sorted([x for sub in lists for x in sub])

def count_by_key(items, key):
    from collections import Counter
    return dict(Counter(i.get(key) for i in items if key in i))

def dedupe_preserve_order(items):
    seen = set()
    return [x for x in items if not (x in seen or seen.add(x))]

def partition_by_predicate(items, pred):
    true, false = [], []
    for i in items: (true if pred(i) else false).append(i)
    return true, false

def sliding_window_max(nums, k):
    if not nums or k <= 0: return []
    from collections import deque
    dq = deque()
    res = []
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] <= n: dq.pop()
        dq.append(i)
        if dq[0] == i - k: dq.popleft()
        if i >= k-1: res.append(nums[dq[0]])
    return res
